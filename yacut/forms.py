from flask_wtf import FlaskForm
from flask_wtf.file import MultipleFileField, FileRequired
from wtforms import StringField, SubmitField
from wtforms.validators import (
    DataRequired,
    Length,
    Optional,
    Regexp,
)

from yacut.constants import (
    ORIGINAL_LINK_MAX_LENGTH,
    SHORT_ALLOWED_CHARS,
    SHORT_MAX_LENGTH,
)


class URLForm(FlaskForm):
    """Форма создания короткой ссылки."""

    original_link = StringField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле'),
            Length(
                max=ORIGINAL_LINK_MAX_LENGTH,
                message=(
                    f'Длинная ссылка не должна превышать '
                    f'{ORIGINAL_LINK_MAX_LENGTH} символов.'
                )
            )
        ]
    )

    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=SHORT_MAX_LENGTH,
                message=(
                    f'Короткая ссылка не должна быть длиннее '
                    f'{SHORT_MAX_LENGTH} символов.'
                )
            ),
            Regexp(
                SHORT_ALLOWED_CHARS,
                message='Допустимы только латинские буквы и цифры.'
            )
        ]
    )

    submit = SubmitField('Создать')


class FilesForm(FlaskForm):
    """Форма загрузки файлов на Яндекс Диск."""

    files = MultipleFileField(
        'Выберите файлы',
        validators=[FileRequired()]
    )

    submit = SubmitField('Загрузить')
