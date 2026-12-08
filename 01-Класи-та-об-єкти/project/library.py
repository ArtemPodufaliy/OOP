from project.book import Book


class Library:
    """Collection of books."""

    def __init__(self):
        self.books: list[Book] = []

    def add(self, book: Book):
        self.books.append(book)

    def find(self, author: str) -> list[Book]:
        return [book for book in self.books if book.author == author]

    def total_pages(self) -> int:
        return sum(book.pages for book in self.books)

    def longest(self) -> Book | None:
        return max(self.books, key=lambda book: book.pages, default=None)
