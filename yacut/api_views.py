from http import HTTPStatus

from flask import abort, jsonify, request

from yacut import app
from yacut.models import URLMap


@app.route('/api/id/', methods=['POST'])
def create_id():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        abort(
            HTTPStatus.BAD_REQUEST,
            description='Отсутствует тело запроса'
        )

    if 'url' not in data:
        abort(
            HTTPStatus.BAD_REQUEST,
            description='"url" является обязательным полем!'
        )

    original_link = data['url']
    short = data.get('custom_id') or None

    try:
        url_map = URLMap.create(
            original=original_link,
            short=short
        )
    except ValueError as error:
        abort(
            HTTPStatus.BAD_REQUEST,
            description=str(error)
        )

    return jsonify({
        'url': url_map.original,
        'short_link': url_map.get_short_link()
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short>/', methods=['GET'])
def get_url(short):
    url_map = URLMap.get_by_params(short=short)

    if url_map is None:
        abort(
            HTTPStatus.NOT_FOUND,
            description='Указанный id не найден'
        )

    return jsonify({
        'url': url_map.original
    }), HTTPStatus.OK
