from flask_wtf import FlaskForm
from flask_wtf.file import MultipleFileField, FileRequired
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, Regexp


class URLForm(FlaskForm):
    original_link = StringField(
        'Длинная ссылка',
        validators=[DataRequired(message='Обязательное поле')]
    )

    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=16,
                message='Короткая ссылка не должна быть длиннее 16 символов.'
            ),
            Regexp(
                r'^[a-zA-Z0-9]+$',
                message='Допустимы только латинские буквы и цифры.'
            )
        ]
    )

    submit = SubmitField('Создать')


class FilesForm(FlaskForm):
    files = MultipleFileField(
        'Выберите файлы',
        validators=[FileRequired()]
    )

    submit = SubmitField('Загрузить')
