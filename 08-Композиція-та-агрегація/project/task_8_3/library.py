from project.task_8_3.book import Book


class Library:
    """Library holds books created outside (aggregation)."""

    def __init__(self, books: list[Book] | None = None):
        self._books = list(books or [])

    @property
    def books(self) -> tuple[Book, ...]:
        return tuple(self._books)

    def add(self, book: Book):
        self._books.append(book)

    def take(self, title: str) -> Book:
        for book in self._books:
            if book.title == title:
                self._books.remove(book)
                return book

        raise ValueError("There is no such book.")
