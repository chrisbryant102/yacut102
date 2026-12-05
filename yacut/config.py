import os


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')

    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URI',
        'sqlite:///yacut.db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    DISK_TOKEN = os.getenv('DISK_TOKEN')
    YANDEX_DISK_API_HOST = 'https://cloud-api.yandex.net/'
    YANDEX_DISK_API_VERSION = 'v1'
