from project.task_8_3.book import Book
from project.task_8_3.library import Library


class Reader:
    """Reader keeps borrowed books (aggregation)."""

    def __init__(self, name: str):
        self.name = name
        self._books: dict[str, Book] = {}

    @property
    def books(self) -> tuple[Book, ...]:
        return tuple(self._books.values())

    def borrow(self, library: Library, title: str):
        if title in self._books:
            raise ValueError("Reader already has this book.")

        self._books[title] = library.take(title)

    def give_back(self, library: Library, title: str):
        if title not in self._books:
            raise ValueError("Reader doesn't have this book.")

        library.add(self._books.pop(title))
