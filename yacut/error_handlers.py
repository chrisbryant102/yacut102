from http import HTTPStatus

from flask import jsonify, render_template, request

from yacut import app, db


@app.errorhandler(HTTPStatus.NOT_FOUND)
def page_not_found(error):
    if request.path.startswith('/api/'):
        return jsonify({
            'message': error.description or 'Указанный id не найден'
        }), HTTPStatus.NOT_FOUND

    return render_template('404.html'), HTTPStatus.NOT_FOUND


@app.errorhandler(HTTPStatus.BAD_REQUEST)
def bad_request(error):
    if request.path.startswith('/api/'):
        return jsonify({
            'message': error.description or 'Некорректный запрос'
        }), HTTPStatus.BAD_REQUEST

    return render_template('404.html'), HTTPStatus.BAD_REQUEST


@app.errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def internal_error(error):
    db.session.rollback()

    if request.path.startswith('/api/'):
        return jsonify({
            'message': 'Внутренняя ошибка сервера'
        }), HTTPStatus.INTERNAL_SERVER_ERROR

    return render_template('404.html'), HTTPStatus.INTERNAL_SERVER_ERROR
