import datetime
import random
import re
from http import HTTPStatus

from flask import url_for
from sqlalchemy.exc import SQLAlchemyError

from yacut import db
from yacut.constants import (
    ORIGINAL_LINK_MAX_LENGTH,
    REDIRECT_ENDPOINT,
    RESERVED_SHORTS,
    SHORT_ALLOWED_CHARS,
    SHORT_GENERATION_ATTEMPTS,
    SHORT_GENERATION_LENGTH,
    SHORT_MAX_LENGTH,
    SHORT_SYMBOLS,
)
from yacut.error_handlers import YaCutError


class URLMap(db.Model):
    """Модель для хранения оригинальных и коротких ссылок."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(
        db.String(ORIGINAL_LINK_MAX_LENGTH),
        nullable=False
    )
    short = db.Column(
        db.String(SHORT_MAX_LENGTH),
        unique=True,
        nullable=False
    )
    timestamp = db.Column(
        db.DateTime,
        default=datetime.datetime.utcnow
    )

    @staticmethod
    def get(short):
        return URLMap.query.filter_by(short=short).first()

    @staticmethod
    def get_unique_short():
        for _ in range(SHORT_GENERATION_ATTEMPTS):
            short = ''.join(
                random.choices(
                    SHORT_SYMBOLS,
                    k=SHORT_GENERATION_LENGTH
                )
            )

            if short not in RESERVED_SHORTS and not URLMap.get(short):
                return short

        raise YaCutError(
            'Не удалось сгенерировать уникальную короткую ссылку.',
            HTTPStatus.INTERNAL_SERVER_ERROR
        )

    @staticmethod
    def create(original, short=None, commit=True):
        if (
            not isinstance(original, str)
            or not original
            or len(original) > ORIGINAL_LINK_MAX_LENGTH
        ):
            raise YaCutError(
                'Указана недопустимая оригинальная ссылка'
            )

        if not short:
            short = URLMap.get_unique_short()
        else:
            if (
                not isinstance(short, str)
                or len(short) > SHORT_MAX_LENGTH
                or not re.fullmatch(SHORT_ALLOWED_CHARS, short)
            ):
                raise YaCutError(
                    'Указано недопустимое имя для короткой ссылки'
                )

            if short in RESERVED_SHORTS or URLMap.get(short):
                raise YaCutError(
                    'Предложенный вариант короткой ссылки уже существует.'
                )

        url_map = URLMap(
            original=original,
            short=short
        )

        try:
            db.session.add(url_map)
            if commit:
                db.session.commit()
        except SQLAlchemyError as error:
            db.session.rollback()
            raise YaCutError(
                'Ошибка при сохранении ссылки',
                HTTPStatus.INTERNAL_SERVER_ERROR
            ) from error

        return url_map

    def get_short_link(self):
        return url_for(
            REDIRECT_ENDPOINT,
            short=self.short,
            _external=True
        )
