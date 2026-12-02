"""Робота з ресурсами та менеджерами контексту."""

from contextlib import contextmanager


class Resource:
    """Ресурс із автоматичним закриттям."""

    def __init__(self, name, log):
        """Зберігає назву ресурсу та журнал подій."""
        self.name = name
        self.log = log

    def __enter__(self):
        """Відкриває ресурс."""
        self.log.append(f"Відкрито {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Закриває ресурс після використання."""
        self.log.append(f"Закрито {self.name}")
        return False


@contextmanager
def opened(name, log):
    """Відкриває ресурс і закриває його після завершення роботи."""

    log.append(f"Відкрито {name}")

    try:
        yield name
    finally:
        log.append(f"Закрито {name}")
