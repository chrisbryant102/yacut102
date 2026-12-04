import datetime
import random
import re

from flask import url_for

from yacut import db
from yacut.constants import (
    ORIGINAL_LINK_MAX_LENGTH,
    REDIRECT_ENDPOINT,
    RESERVED_SHORT_LINKS,
    SHORT_LINK_ALLOWED_CHARS,
    SHORT_LINK_GENERATION_ATTEMPTS,
    SHORT_LINK_GENERATION_LENGTH,
    SHORT_LINK_MAX_LENGTH,
    SHORT_LINK_SYMBOLS,
)


class URLMap(db.Model):
    """Модель для хранения оригинальных и коротких ссылок."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(
        db.String(ORIGINAL_LINK_MAX_LENGTH),
        nullable=False
    )
    short = db.Column(
        db.String(SHORT_LINK_MAX_LENGTH),
        unique=True,
        nullable=False
    )
    timestamp = db.Column(
        db.DateTime,
        default=datetime.datetime.utcnow
    )

    @staticmethod
    def get_by_params(**kwargs):
        """Получает запись по заданным параметрам."""
        return URLMap.query.filter_by(**kwargs).first()

    @staticmethod
    def get_unique_short():
        """Генерирует уникальную короткую ссылку."""
        for _ in range(SHORT_LINK_GENERATION_ATTEMPTS):
            short = ''.join(
                random.choices(
                    SHORT_LINK_SYMBOLS,
                    k=SHORT_LINK_GENERATION_LENGTH
                )
            )

            if (
                short not in RESERVED_SHORT_LINKS
                and not URLMap.get_by_params(short=short)
            ):
                return short

        raise RuntimeError(
            'Не удалось сгенерировать уникальную короткую ссылку.'
        )

    @staticmethod
    def create(original, short=None, commit=True):
        """Создаёт новую короткую ссылку."""
        if (
            not isinstance(original, str)
            or not original
            or len(original) > ORIGINAL_LINK_MAX_LENGTH
        ):
            raise ValueError(
                'Некорректная длина оригинальной ссылки.'
            )

        if short is None:
            short = URLMap.get_unique_short()
        elif (
            not isinstance(short, str)
            or len(short) > SHORT_LINK_MAX_LENGTH
            or not re.fullmatch(SHORT_LINK_ALLOWED_CHARS, short)
            or short in RESERVED_SHORT_LINKS
        ):
            raise ValueError(
                'Указано недопустимое имя для короткой ссылки'
            )
        elif URLMap.get_by_params(short=short):
            raise ValueError(
                'Предложенный вариант короткой ссылки уже существует.'
            )

        url_map = URLMap(
            original=original,
            short=short
        )
        db.session.add(url_map)

        try:
            if commit:
                db.session.commit()
            else:
                db.session.flush()
        except Exception:
            db.session.rollback()
            raise

        return url_map

    @staticmethod
    def create_many(originals):
        """Создаёт несколько коротких ссылок одной транзакцией."""
        url_maps = []

        try:
            for original in originals:
                url_maps.append(
                    URLMap.create(
                        original=original,
                        commit=False
                    )
                )

            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

        return url_maps

    def get_short_link(self):
        """Формирует полный URL короткой ссылки."""
        return url_for(
            REDIRECT_ENDPOINT,
            short=self.short,
            _external=True
        )
