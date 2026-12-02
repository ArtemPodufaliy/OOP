
"""Клас для порівняння версій програм."""

from functools import total_ordering


@total_ordering
class Version:
    """Зберігає версію у вигляді числових компонентів."""

    def __init__(self, version):
        if not isinstance(version, str) or not version:
            raise ValueError("Версія повинна бути рядком")

        parts = version.split(".")

        # Кожна частина повинна бути невід'ємним цілим числом
        if any(not part.isdigit() for part in parts):
            raise ValueError("Некоректний формат версії")

        self.parts = tuple(int(part) for part in parts)

        # Прибираємо нулі в кінці, щоб 1.2 дорівнювала 1.2.0
        parts_list = list(self.parts)
        while len(parts_list) > 1 and parts_list[-1] == 0:
            parts_list.pop()

        self.parts = tuple(parts_list)

    def __str__(self):
        return ".".join(str(part) for part in self.parts)

    def __repr__(self):
        return f"Version('{self}')"

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        # Доповнюємо коротшу версію нулями для порівняння
        size = max(len(self.parts), len(other.parts))
        a = self.parts + (0,) * (size - len(self.parts))
        b = other.parts + (0,) * (size - len(other.parts))

        return a < b

    def __hash__(self):
        return hash(self.parts)


if __name__ == "__main__":
    versions = [
        Version("1.2.10"),
        Version("1.2.9"),
        Version("2.0.0"),
        Version("1.1.5")
    ]

    print("Початковий список:", versions)
    print("Відсортований список:", sorted(versions))

