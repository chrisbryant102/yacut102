import re
import string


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
    f'^[{re.escape(SHORT_SYMBOLS)}]+$'
)

# Максимальное количество попыток генерации уникальной ссылки.
SHORT_GENERATION_ATTEMPTS = 100

# Зарезервированные короткие имена.
RESERVED_SHORTS = ('files',)

# Endpoint функции переадресации.
REDIRECT_ENDPOINT = 'redirect_view'
