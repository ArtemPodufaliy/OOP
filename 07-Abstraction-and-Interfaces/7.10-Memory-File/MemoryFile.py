
"""Інтерфейси читання та запису."""
from abc import ABC, abstractmethod


class Readable(ABC):
    """Об'єкт, з якого можна читати."""

    @abstractmethod
    def read(self):
        pass


class Writable(ABC):
    """Об'єкт, у який можна записувати."""

    @abstractmethod
    def write(self, text):
        pass


class MemoryFile(Readable, Writable):
    """Файл у пам'яті з читанням і записом."""

    def __init__(self, text=""):
        if not isinstance(text, str):
            raise TypeError("Вміст має бути рядком")
        self.content = text

    def read(self):
        return self.content

    def write(self, text):
        if not isinstance(text, str):
            raise TypeError("Можна записувати лише рядок")
        self.content = text


class ReadOnlyFile(Readable):
    """Файл лише для читання."""

    def __init__(self, text):
        if not isinstance(text, str):
            raise TypeError("Вміст має бути рядком")
        self.content = text

    def read(self):
        return self.content


def copy(src, dst):
    """Копіює вміст з читабельного об'єкта у доступний для запису."""
    if not isinstance(src, Readable):
        raise TypeError("Джерело має підтримувати read()")
    if not isinstance(dst, Writable):
        raise TypeError("Ціль має підтримувати write()")

    dst.write(src.read())


if __name__ == "__main__":
    source = ReadOnlyFile("Приклад тексту")
    target = MemoryFile()
    copy(source, target)
    print(target.read())

