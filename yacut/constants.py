# Максимальная длина оригинальной ссылки.
ORIGINAL_LINK_MAX_LENGTH = 2048

# Максимальная длина короткой ссылки.
SHORT_LINK_MAX_LENGTH = 16

# Длина автоматически генерируемой короткой ссылки.
SHORT_LINK_GENERATION_LENGTH = 6

# Регулярное выражение для проверки короткой ссылки.
SHORT_LINK_ALLOWED_CHARS = r'^[a-zA-Z0-9]+$'

# Символы для генерации коротких ссылок.
SHORT_LINK_SYMBOLS = (
    'abcdefghijklmnopqrstuvwxyz'
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    '0123456789'
)

# Максимальное количество попыток генерации уникальной ссылки.
SHORT_LINK_GENERATION_ATTEMPTS = 100

# Зарезервированные короткие имена.
RESERVED_SHORT_LINKS = ('files',)

# Endpoint функции переадресации.
REDIRECT_ENDPOINT = 'redirect_view'
