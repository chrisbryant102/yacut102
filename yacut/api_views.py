from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.error_handlers import YaCutError
from yacut.models import URLMap


@app.route('/api/id/', methods=['POST'])
def create_id():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        raise YaCutError('Отсутствует тело запроса')

    if 'url' not in data:
        raise YaCutError('"url" является обязательным полем!')

    url_map = URLMap.create(
        original=data['url'],
        short=data.get('custom_id')
    )

    return jsonify({
        'url': url_map.original,
        'short_link': url_map.get_short_link()
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short>/', methods=['GET'])
def get_url(short):
    url_map = URLMap.get(short)

    if url_map is None:
        raise YaCutError(
            'Указанный id не найден',
            HTTPStatus.NOT_FOUND
        )

    return jsonify({
        'url': url_map.original
    }), HTTPStatus.OK
