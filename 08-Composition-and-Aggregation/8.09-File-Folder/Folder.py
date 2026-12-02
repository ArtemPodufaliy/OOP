
"""Файли та папки з рекурсивною композицією."""


class File:
    """Файл є окремим елементом файлової структури."""

    def __init__(self, name, size):
        if not isinstance(name, str) or not name.strip() or "/" in name:
            raise ValueError("Некоректна назва файлу")

        if not isinstance(size, (int, float)) or isinstance(size, bool) or size < 0:
            raise ValueError("Розмір має бути невід'ємним")

        self.name = name
        self.size = size

    def total_size(self):
        return self.size

    def count_files(self):
        return 1

    def find(self, name, path=""):
        current = f"{path}/{self.name}" if path else self.name
        return current if self.name == name else None


class Folder:
    """Папка володіє вкладеними файлами й папками (рекурсивна композиція)."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip() or "/" in name:
            raise ValueError("Некоректна назва папки")

        self.name = name
        self._items = []

    def add(self, item):
        if not isinstance(item, (File, Folder)):
            raise TypeError("Можна додавати лише File або Folder")

        if item is self or (isinstance(item, Folder) and item._contains(self)):
            raise ValueError("Не можна створювати циклічну структуру")

        if any(existing.name == item.name for existing in self._items):
            raise ValueError("Елемент з такою назвою вже існує")

        self._items.append(item)

    def _contains(self, target):
        return any(
            item is target or
            (isinstance(item, Folder) and item._contains(target))
            for item in self._items
        )

    def items(self):
        return tuple(self._items)

    def total_size(self):
        return sum(item.total_size() for item in self._items)

    def count_files(self):
        return sum(item.count_files() for item in self._items)

    def find(self, name, path=""):
        current = f"{path}/{self.name}" if path else self.name

        if self.name == name:
            return current

        for item in self._items:
            result = item.find(name, current)
            if result is not None:
                return result

        return None


if __name__ == "__main__":
    root = Folder("root")
    docs = Folder("docs")

    docs.add(File("notes.txt", 12))
    root.add(docs)
    root.add(File("photo.png", 30))

    print(root.total_size(), root.count_files())
    print(root.find("notes.txt"))

