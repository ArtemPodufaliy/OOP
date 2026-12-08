from project.book import Book
from project.library import Library


def test_find_returns_books_of_author():
    library = Library()
    book = Book("First", "Author A", 100)
    library.add(book)
    library.add(Book("Second", "Author B", 200))

    assert library.find("Author A") == [book]


def test_total_pages_returns_sum():
    library = Library()
    library.add(Book("First", "Author A", 100))
    library.add(Book("Second", "Author B", 200))

    assert library.total_pages() == 300


def test_longest_returns_none_when_empty():
    assert Library().longest() is None
