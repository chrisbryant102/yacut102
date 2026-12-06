from http import HTTPStatus

from flask import jsonify, render_template, request

from yacut import app


class YaCutError(Exception):
    """Базовое исключение приложения YaCut."""

    def __init__(
        self,
        message='Некорректный запрос',
        status_code=HTTPStatus.BAD_REQUEST
    ):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


@app.errorhandler(YaCutError)
def handle_yacut_error(error):
    if request.path.startswith('/api/'):
        return jsonify({'message': error.message}), error.status_code

    return render_template('404.html'), error.status_code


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
    if request.path.startswith('/api/'):
        return jsonify({
            'message': 'Внутренняя ошибка сервера'
        }), HTTPStatus.INTERNAL_SERVER_ERROR

    return render_template('404.html'), HTTPStatus.INTERNAL_SERVER_ERROR
