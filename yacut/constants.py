import re
import string
from pathlib import Path


# Максимальная длина оригинальной ссылки.
ORIGINAL_LINK_MAX_LENGTH = 2048

# Максимальная длина короткой ссылки.
SHORT_MAX_LENGTH = 16

# Длина автоматически генерируемой короткой ссылки.
SHORT_GENERATION_LENGTH = 6

# Допустимые символы короткой ссылки.
SHORT_SYMBOLS = string.ascii_letters + string.digits

# Регулярное выражение для проверки короткой ссылки.
SHORT_ALLOWED_CHARS = (
    rf'^[{re.escape(SHORT_SYMBOLS)}]+\Z'
)

SHORT_ALLOWED_CHARS_MESSAGE = (
    'Допустимы только латинские буквы и цифры.'
)

# Максимальное количество попыток генерации уникальной ссылки.
SHORT_GENERATION_ATTEMPTS = 100

# Зарезервированные короткие имена.
RESERVED_SHORTS = ('files', 'docs')

# Endpoint функции переадресации.
REDIRECT_ENDPOINT = 'redirect_view'

# Путь к спецификации OpenAPI.
OPENAPI_FILE = Path(__file__).resolve().parent.parent / 'openapi.yml'
