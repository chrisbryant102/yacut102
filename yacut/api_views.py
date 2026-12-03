from http import HTTPStatus

from flask import jsonify, request

from yacut import app, db
from yacut.models import URLMap
from yacut.views import get_unique_short_id


@app.route('/api/id/', methods=['POST'])
def create_id():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            'message': 'Отсутствует тело запроса'
        }), HTTPStatus.BAD_REQUEST

    original_link = data.get('url')

    if not original_link:
        return jsonify({
            'message': '"url" является обязательным полем!'
        }), HTTPStatus.BAD_REQUEST

    custom_id = data.get('custom_id')

    if custom_id:
        if (
            not isinstance(custom_id, str)
            or len(custom_id) > 16
            or not custom_id.isascii()
            or not custom_id.isalnum()
        ):
            return jsonify({
                'message': 'Указано недопустимое имя для короткой ссылки'
            }), HTTPStatus.BAD_REQUEST

        if URLMap.query.filter_by(short=custom_id).first():
            return jsonify({
                'message': (
                    'Предложенный вариант короткой ссылки уже существует.'
                )
            }), HTTPStatus.BAD_REQUEST
    else:
        custom_id = get_unique_short_id()

    url_map = URLMap(
        original=original_link,
        short=custom_id
    )

    db.session.add(url_map)
    db.session.commit()

    short_link = request.host_url.rstrip('/') + '/' + custom_id

    return jsonify({
        'url': original_link,
        'short_link': short_link
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_url(short_id):
    url_map = URLMap.query.filter_by(short=short_id).first()

    if url_map is None:
        return jsonify({
            'message': 'Указанный id не найден'
        }), HTTPStatus.NOT_FOUND

    return jsonify({
        'url': url_map.original
    }), HTTPStatus.OK
