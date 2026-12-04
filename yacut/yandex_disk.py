import asyncio

import aiohttp

from yacut import app


API_HOST = app.config['API_HOST']
API_VERSION = app.config['API_VERSION']
DISK_TOKEN = app.config['DISK_TOKEN']

AUTH_HEADERS = {
    'Authorization': f'OAuth {DISK_TOKEN}'
}

REQUEST_UPLOAD_URL = (
    f'{API_HOST}{API_VERSION}/disk/resources/upload'
)

DOWNLOAD_LINK_URL = (
    f'{API_HOST}{API_VERSION}/disk/resources/download'
)


async def get_upload_url(session, filename):
    """Получает ссылку для загрузки файла на Яндекс Диск."""
    params = {
        'path': 'app:/' + filename,
        'overwrite': 'false'
    }

    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=AUTH_HEADERS,
        params=params
    ) as response:
        response.raise_for_status()
        data = await response.json()
        return data['href']


async def upload_file(session, upload_url, file_data):
    """Загружает файл на Яндекс Диск."""
    async with session.put(
        upload_url,
        data=file_data
    ) as response:
        response.raise_for_status()


async def get_download_url(session, disk_path):
    """Получает ссылку для скачивания файла с Яндекс Диска."""
    params = {
        'path': disk_path
    }

    async with session.get(
        DOWNLOAD_LINK_URL,
        headers=AUTH_HEADERS,
        params=params
    ) as response:
        response.raise_for_status()
        data = await response.json()
        return data['href']


async def upload_and_get_link(session, file):
    """Загружает файл и получает ссылку для скачивания."""
    filename = file.filename
    file_data = file.read()

    upload_url = await get_upload_url(session, filename)
    await upload_file(session, upload_url, file_data)

    disk_path = 'app:/' + filename
    download_url = await get_download_url(session, disk_path)

    return file, download_url


async def _upload_files(files):
    """Асинхронно загружает несколько файлов."""
    async with aiohttp.ClientSession() as session:
        return await asyncio.gather(
            *[
                upload_and_get_link(session, file)
                for file in files
            ]
        )


def upload_files(files):
    """Загружает файлы и возвращает ссылки для скачивания."""
    try:
        if not DISK_TOKEN:
            raise RuntimeError('Не задан токен Яндекс Диска.')

        return asyncio.run(_upload_files(files))
    except Exception as error:
        raise RuntimeError(
            'Не удалось загрузить файлы на Яндекс Диск.'
        ) from error
