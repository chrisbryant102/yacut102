from http import HTTPStatus

from flask import (
    flash,
    redirect,
    render_template,
    send_file,
)

from yacut import app, db, yandex_disk
from yacut.constants import OPENAPI_FILE, REDIRECT_ENDPOINT
from yacut.error_handlers import YaCutError
from yacut.forms import FilesForm, URLForm
from yacut.models import URLMap


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLForm()

    if not form.validate_on_submit():
        return render_template('index.html', form=form)

    try:
        return render_template(
            'index.html',
            form=form,
            short_link=URLMap.create(
                original=form.original_link.data,
                short=form.custom_id.data
            ).get_short_link()
        )
    except YaCutError as error:
        flash(error.message)
        return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
def files_view():
    form = FilesForm()

    if not form.validate_on_submit():
        return render_template('files.html', form=form)

    try:
        results = yandex_disk.upload_files(form.files.data)

        if len(results) != len(form.files.data):
            raise ValueError('Не все файлы были загружены.')

        download_urls = [
            result[1] if isinstance(result, tuple) else result
            for result in results
        ]

        uploaded_files = [
            {
                'filename': file.filename,
                'short_link': URLMap.create(
                    original=download_url,
                    commit=(index == len(download_urls) - 1)
                ).get_short_link()
            }
            for index, (file, download_url) in enumerate(
                zip(form.files.data, download_urls)
            )
        ]

    except Exception as error:
        db.session.rollback()
        flash(
            error.message
            if isinstance(error, YaCutError)
            else str(error)
        )
        return render_template('files.html', form=form)

    return render_template(
        'files.html',
        form=form,
        uploaded_files=uploaded_files
    )


@app.route('/docs')
def api_docs():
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
