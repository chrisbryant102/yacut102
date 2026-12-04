from flask import flash, redirect, render_template

from yacut import app
from yacut.constants import REDIRECT_ENDPOINT
from yacut.forms import FilesForm, URLForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLForm()

    if not form.validate_on_submit():
        return render_template('index.html', form=form)

    try:
        url_map = URLMap.create(
            original=form.original_link.data,
            short=form.custom_id.data or None
        )
    except ValueError as error:
        flash(str(error))
        return render_template('index.html', form=form)

    return render_template(
        'index.html',
        form=form,
        short_link=url_map.get_short_link()
    )


@app.route('/files', methods=['GET', 'POST'])
def files_view():
    form = FilesForm()

    if not form.validate_on_submit():
        return render_template('files.html', form=form)

    try:
        uploaded_files = upload_files(form.files.data)

        if not uploaded_files:
            flash('Не удалось загрузить файлы.')
            return render_template('files.html', form=form)

        url_maps = URLMap.create_many(
            [download_url for _, download_url in uploaded_files]
        )

        result = [
            {
                'filename': file.filename,
                'short_link': url_map.get_short_link()
            }
            for (file, _), url_map in zip(uploaded_files, url_maps)
        ]

    except Exception:
        flash('При загрузке файлов произошла ошибка.')
        return render_template('files.html', form=form)

    return render_template(
        'files.html',
        form=form,
        uploaded_files=result
    )


@app.route(
    '/<string:short>',
    endpoint=REDIRECT_ENDPOINT
)
def redirect_view(short):
    url_map = URLMap.get_by_params(short=short)

    if url_map is None:
        return render_template('404.html'), 404

    return redirect(url_map.original)
