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
    SHORT_ALLOWED_CHARS_MESSAGE,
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
                    'Превышена максимальная длина оригинальной ссылки. '
                    f'Лимит символов: {ORIGINAL_LINK_MAX_LENGTH}.'
                )
            )
        ]
    )

    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(strip_whitespace=False),
            Length(
                max=SHORT_MAX_LENGTH,
                message=(
                    'Превышена максимальная длина короткой ссылки. '
                    f'Лимит символов: {SHORT_MAX_LENGTH}.'
                )
            ),
            Regexp(
                SHORT_ALLOWED_CHARS,
                message=SHORT_ALLOWED_CHARS_MESSAGE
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
