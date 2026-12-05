from http import HTTPStatus
from pathlib import Path

from flask import (
    flash,
    redirect,
    render_template,
    send_file,
)
from sqlalchemy.exc import SQLAlchemyError

from yacut import app, db
from yacut.constants import REDIRECT_ENDPOINT
from yacut.forms import FilesForm, URLForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files


OPENAPI_FILE = Path(__file__).resolve().parent.parent / 'openapi.yml'


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLForm()

    if not form.validate_on_submit():
        return render_template('index.html', form=form)

    try:
        short_link = URLMap.create(
            original=form.original_link.data,
            short=form.custom_id.data
        ).get_short_link()
    except (ValueError, RuntimeError) as error:
        flash(str(error))
        return render_template('index.html', form=form)
    except SQLAlchemyError as error:
        db.session.rollback()
        flash(str(error))
        return render_template('index.html', form=form)

    return render_template(
        'index.html',
        form=form,
        short_link=short_link
    )


@app.route('/files', methods=['GET', 'POST'])
def files_view():
    form = FilesForm()

    if not form.validate_on_submit():
        return render_template('files.html', form=form)

    try:
        uploaded_files = upload_files(form.files.data)
    except RuntimeError as error:
        flash(str(error))
        return render_template('files.html', form=form)

    url_maps = []

    try:
        for file, download_url in uploaded_files:
            url_map = URLMap(
                original=download_url,
                short=URLMap.get_unique_short()
            )
            db.session.add(url_map)
            url_maps.append((file, url_map))

        db.session.commit()

    except (RuntimeError, SQLAlchemyError) as error:
        db.session.rollback()
        flash(str(error))
        return render_template('files.html', form=form)

    return render_template(
        'files.html',
        form=form,
        uploaded_files=[
            {
                'filename': file.filename,
                'short_link': url_map.get_short_link()
            }
            for file, url_map in url_maps
        ]
    )


@app.route('/docs')
def api_docs():
    return render_template('docs.html')


@app.route('/openapi.yml')
def openapi_spec():
    return send_file(
        OPENAPI_FILE,
        mimetype='application/yaml'
    )


@app.route(
    '/<string:short>',
    endpoint=REDIRECT_ENDPOINT
)
def redirect_view(short):
    url_map = URLMap.get(short)

    if url_map is None:
        return render_template('404.html'), HTTPStatus.NOT_FOUND

    return redirect(url_map.original)
