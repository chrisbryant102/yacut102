from http import HTTPStatus

from flask import (
    flash,
    redirect,
    render_template,
    send_from_directory,
)

from yacut import app
from yacut.constants import OPENAPI_FILE, REDIRECT_ENDPOINT
from yacut.error_handlers import YaCutError
from yacut.forms import FilesForm, URLForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files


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
        download_urls = upload_files(form.files.data)
    except Exception as error:
        flash(str(error))
        return render_template('files.html', form=form)

    uploaded_files_result = []

    try:
        for file, download_url in zip(
            form.files.data,
            download_urls
        ):
            url_map = URLMap.create(original=download_url)

            uploaded_files_result.append({
                'filename': file.filename,
                'short_link': url_map.get_short_link()
            })
    except YaCutError as error:
        flash(error.message)
        return render_template('files.html', form=form)

    return render_template(
        'files.html',
        form=form,
        uploaded_files=uploaded_files_result
    )


@app.route('/docs')
def api_docs():
    return render_template('docs.html')


app.add_url_rule(
    '/openapi.yml',
    'openapi_spec',
    lambda: send_from_directory(
        OPENAPI_FILE.parent,
        OPENAPI_FILE.name,
        mimetype='application/yaml'
    )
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
