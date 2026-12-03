
import asyncio
import random
import string

from flask import flash, redirect, render_template, url_for

from yacut import app, db
from yacut.forms import URLForm, FilesForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files


def get_unique_short_id():
    """Генерирует уникальный короткий идентификатор из 6 символов."""
    characters = string.ascii_letters + string.digits

    while True:
        short_id = ''.join(
            random.choices(characters, k=6)
        )

        if not URLMap.query.filter_by(short=short_id).first():
            return short_id


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLForm()

    if form.validate_on_submit():
        original_link = form.original_link.data
        custom_id = form.custom_id.data

        if custom_id:
            if (
                custom_id == 'files'
                or URLMap.query.filter_by(short=custom_id).first()
            ):
                flash(
                    'Предложенный вариант короткой ссылки уже существует.'
                )
                return render_template('index.html', form=form)

            short_id = custom_id
        else:
            short_id = get_unique_short_id()

        url_map = URLMap(
            original=original_link,
            short=short_id
        )

        db.session.add(url_map)
        db.session.commit()

        short_link = url_for(
            'redirect_view',
            short_id=short_id,
            _external=True
        )

        return render_template(
            'index.html',
            form=form,
            short_link=short_link
        )

    return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
def files_view():
    form = FilesForm()

    if form.validate_on_submit():
        files = form.files.data
        download_urls = asyncio.run(upload_files(files))

        uploaded_files = []

        for file, download_url in zip(files, download_urls):
            short_id = get_unique_short_id()

            url_map = URLMap(
                original=download_url,
                short=short_id
            )

            db.session.add(url_map)
            db.session.flush()

            short_link = url_for(
                'redirect_view',
                short_id=short_id,
                _external=True
            )

            uploaded_files.append({
                'filename': file.filename,
                'short_link': short_link
            })

        db.session.commit()

        return render_template(
            'files.html',
            form=form,
            uploaded_files=uploaded_files
        )

    return render_template('files.html', form=form)


@app.route('/<string:short_id>')
def redirect_view(short_id):
    url_map = URLMap.query.filter_by(short=short_id).first_or_404()
    return redirect(url_map.original)
