
"""Приклад використання міксинів."""


class ReprMixin:
    """Створює текстове представлення об'єкта."""

    def __repr__(self):
        values = ", ".join(
            f"{key}={value!r}"
            for key, value in self.__dict__.items()
        )

        return f"{self.__class__.__name__}({values})"


class EqMixin:
    """Порівнює об'єкти за їхніми атрибутами."""

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented

        return self.__dict__ == other.__dict__


class Point(ReprMixin, EqMixin):
    """Клас точки з координатами."""

    def __init__(self, x, y):
        if not isinstance(x, (int, float)) or isinstance(x, bool):
            raise ValueError("Координата x повинна бути числом")

        if not isinstance(y, (int, float)) or isinstance(y, bool):
            raise ValueError("Координата y повинна бути числом")

        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Клас книги з назвою та автором."""

    def __init__(self, title, author):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Потрібно вказати назву книги")

        if not isinstance(author, str) or not author.strip():
            raise ValueError("Потрібно вказати автора")

        self.title = title.strip()
        self.author = author.strip()


if __name__ == "__main__":
    point = Point(3, 5)

    book = Book("Кобзар", "Тарас Шевченко")

    print(point)
    print(repr(point))
    print(book)
    print(point == Point(3, 5))

