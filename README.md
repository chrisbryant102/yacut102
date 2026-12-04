# YaCut

YaCut — сервис укорачивания длинных ссылок. Позволяет создавать короткие ссылки, задавать собственные идентификаторы и получать ссылки на загруженные в Яндекс Диск файлы.

## Установка и запуск проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/chrisbryant102/yacut102.git
cd yacut102
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

### 3. Активация виртуального окружения

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Установка зависимостей

Обновите менеджер пакетов:

```bash
python -m pip install --upgrade pip
```

Установите зависимости проекта:

```bash
pip install -r requirements.txt
```

### 5. Настройка переменных окружения

При необходимости создайте файл `.env` в корневой директории проекта.

Пример содержимого:

```env
SECRET_KEY=your-secret-key
DATABASE_URI=sqlite:///db.sqlite3
DISK_TOKEN=your-yandex-disk-token
```

- `SECRET_KEY` — секретный ключ Flask.
- `DATABASE_URI` — адрес базы данных.
- `DISK_TOKEN` — OAuth-токен Яндекс Диска, необходимый для загрузки файлов.

Если переменные не заданы, проект использует значения по умолчанию для секретного ключа и SQLite. Для загрузки файлов на Яндекс Диск необходимо указать действительный `DISK_TOKEN`.

### 6. Запуск проекта

```bash
flask --app yacut run
```

После запуска приложение будет доступно по адресу:

http://127.0.0.1:5000/

## Технологический стек

- Python
- Flask
- Flask-SQLAlchemy
- Flask-WTF
- WTForms
- SQLite
- aiohttp
- python-dotenv
- Яндекс Диск API

## Автор

**Рысаев Ильдус Забирович**

GitHub: https://github.com/chrisbryant102/yacut102
