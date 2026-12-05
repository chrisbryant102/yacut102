import re
from http import HTTPStatus

from flask import jsonify, request
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.exceptions import (
    BadRequest,
    InternalServerError,
    NotFound,
)

from yacut import app, db
from yacut.constants import (
    SHORT_ALLOWED_CHARS,
    SHORT_MAX_LENGTH,
)
from yacut.models import URLMap


@app.route('/api/id/', methods=['POST'])
def create_id():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        raise BadRequest(
            description='Отсутствует тело запроса'
        )

    if 'url' not in data:
        raise BadRequest(
            description='"url" является обязательным полем!'
        )

    short = data.get('custom_id')

    if short == '':
        short = None

    if short is not None and (
        not isinstance(short, str)
        or len(short) > SHORT_MAX_LENGTH
        or not re.fullmatch(SHORT_ALLOWED_CHARS, short)
    ):
        raise BadRequest(
            description=(
                'Указано недопустимое имя для короткой ссылки'
            )
        )

    try:
        short_link = URLMap.create(
            original=data['url'],
            short=short
        ).get_short_link()
    except (ValueError, RuntimeError) as error:
        raise BadRequest(description=str(error)) from error
    except SQLAlchemyError as error:
        db.session.rollback()
        raise InternalServerError() from error

    return jsonify({
        'url': data['url'],
        'short_link': short_link
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short>/', methods=['GET'])
def get_url(short):
    url_map = URLMap.get(short)

    if url_map is None:
        raise NotFound(
            description='Указанный id не найден'
        )

    return jsonify({
        'url': url_map.original
    }), HTTPStatus.OK
