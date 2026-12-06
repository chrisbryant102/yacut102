# YaCut

YaCut — сервис для создания коротких ссылок и загрузки файлов на Яндекс Диск.

## Возможности

- Создание коротких ссылок.
- Возможность задавать собственные короткие идентификаторы.
- Автоматическая генерация коротких идентификаторов.
- Перенаправление по коротким ссылкам.
- Загрузка нескольких файлов на Яндекс Диск.
- Получение коротких ссылок на загруженные файлы.
- REST API для работы с короткими ссылками.
- Спецификация API в формате OpenAPI.

## Технологии

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-WTF
- WTForms
- SQLite
- aiohttp
- python-dotenv
- Yandex Disk API
- pytest
- flake8

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/chrisbryant102/yacut102.git
cd yacut102
```

### 2. Создание виртуального окружения

Windows (Git Bash):

```bash
python -m venv venv
source venv/Scripts/activate
```

Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux и macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

В корне проекта создайте файл `.env`:

```env
SECRET_KEY=your-secret-key
DATABASE_URI=sqlite:///yacut.db
YANDEX_DISK_TOKEN=your-yandex-disk-token
```

- `SECRET_KEY` — секретный ключ Flask.
- `DATABASE_URI` — адрес базы данных.
- `YANDEX_DISK_TOKEN` — OAuth-токен Яндекс Диска для загрузки файлов.

Для загрузки файлов необходимо получить действительный OAuth-токен Яндекс Диска.

Не публикуйте файл `.env` и не добавляйте его в репозиторий.

### 5. Инициализация базы данных

При первом запуске создайте миграцию и примените её:

```bash
flask --app yacut db init
flask --app yacut db migrate -m "Initial migration"
flask --app yacut db upgrade
```

Если папка `migrations` уже существует и содержит необходимые миграции, достаточно выполнить:

```bash
flask --app yacut db upgrade
```

### 6. Запуск приложения

```bash
flask --app yacut run
```

После запуска приложение будет доступно по адресу:

[http://127.0.0.1:5000/](http://127.0.0.1:5000/)

## Страницы приложения

| Адрес | Назначение |
|---|---|
| `/` | Создание коротких ссылок |
| `/files` | Загрузка файлов на Яндекс Диск |
| `/docs` | Спецификация OpenAPI в формате YAML |

## Использование

Для создания короткой ссылки откройте [главную страницу](http://127.0.0.1:5000/).

Укажите исходный URL и при необходимости собственный короткий идентификатор. Если оставить поле идентификатора пустым, приложение сгенерирует его автоматически.

Для загрузки файлов перейдите на [страницу загрузки](http://127.0.0.1:5000/files).

После успешной загрузки приложение создаст короткие ссылки для скачивания файлов.

## API

Спецификация API доступна по адресу:

[http://127.0.0.1:5000/docs](http://127.0.0.1:5000/docs)

### Создание короткой ссылки

**POST** `/api/id/`

Пример запроса:

```json
{
  "url": "https://example.com",
  "custom_id": "example"
}
```

Параметр `custom_id` необязательный.

Пример успешного ответа (`201 Created`):

```json
{
  "url": "https://example.com",
  "short_link": "http://127.0.0.1:5000/example"
}
```

### Получение оригинальной ссылки

**GET** `/api/id/{short}/`

Пример запроса:

```bash
curl http://127.0.0.1:5000/api/id/example/
```

Пример успешного ответа (`200 OK`):

```json
{
  "url": "https://example.com"
}
```

### Возможные ошибки API

- `400 Bad Request` — некорректный запрос или недопустимый короткий идентификатор.
- `404 Not Found` — короткий идентификатор не найден.

## Тестирование

Запуск тестов:

```bash
pytest
```

Проверка стиля кода:

```bash
flake8
```

## Автор

**Рысаев Ильдус Забирович**

GitHub: [chrisbryant102](https://github.com/chrisbryant102)

Репозиторий проекта: [YaCut](https://github.com/chrisbryant102/yacut102)

Email: [e7328789@yandex.ru](mailto:e7328789@yandex.ru)
