"""Перевірка порту та обробка помилок конфігурації."""


class ConfigError(Exception):
    """Виняток для помилок конфігурації."""


def load_port(config):
    """Отримує порт та перевіряє його значення."""

    try:
        port = int(config["port"])
    except KeyError as error:
        raise ConfigError("У конфігурації немає порту") from error
    except (ValueError, TypeError) as error:
        raise ConfigError("Порт повинен бути числом") from error

    if not 1 <= port <= 65535:
        raise ConfigError("Порт повинен бути від 1 до 65535")

    return port
