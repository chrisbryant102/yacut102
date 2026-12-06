import datetime
import random
import re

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
            'Не удалось сгенерировать уникальную короткую ссылку '
            f'за {SHORT_GENERATION_ATTEMPTS} попыток.',
            500
        )

    @staticmethod
    def _validate_original(original):
        if not isinstance(original, str) or not original:
            raise YaCutError('Не указана оригинальная ссылка.')

        if len(original) > ORIGINAL_LINK_MAX_LENGTH:
            raise YaCutError(
                'Длина оригинальной ссылки не должна превышать '
                f'{ORIGINAL_LINK_MAX_LENGTH} символов.'
            )

    @staticmethod
    def _validate_short(short):
        if not isinstance(short, str):
            raise YaCutError(
                'Указано недопустимое имя для короткой ссылки'
            )

        if len(short) > SHORT_MAX_LENGTH:
            raise YaCutError(
                'Указано недопустимое имя для короткой ссылки'
            )

        if not re.fullmatch(SHORT_ALLOWED_CHARS, short):
            raise YaCutError(
                'Указано недопустимое имя для короткой ссылки'
            )

        if short in RESERVED_SHORTS or URLMap.get(short):
            raise YaCutError(
                'Предложенный вариант короткой ссылки уже существует.'
            )

    @classmethod
    def _build(cls, original, short=None, existing_shorts=None):
        cls._validate_original(original)

        short = short or cls.get_unique_short()

        if existing_shorts is not None and short in existing_shorts:
            raise YaCutError(
                'Предложенный вариант короткой ссылки уже существует.'
            )

        cls._validate_short(short)

        if existing_shorts is not None:
            existing_shorts.add(short)

        return cls(original=original, short=short)

    @classmethod
    def create(cls, original, short=None):
        url_map = cls._build(original, short)

        try:
            db.session.add(url_map)
            db.session.commit()
        except SQLAlchemyError as error:
            db.session.rollback()
            raise YaCutError(
                'Не удалось сохранить ссылку.',
                500
            ) from error

        return url_map

    @classmethod
    def create_many(cls, links):
        existing_shorts = set()
        url_maps = [
            cls._build(
                link['original'],
                link.get('short'),
                existing_shorts
            )
            for link in links
        ]

        try:
            db.session.add_all(url_maps)
            db.session.commit()
        except SQLAlchemyError as error:
            db.session.rollback()
            raise YaCutError(
                'Не удалось сохранить ссылки.',
                500
            ) from error

        return url_maps

    def get_short_link(self):
        return url_for(
            REDIRECT_ENDPOINT,
            short=self.short,
            _external=True
        )
