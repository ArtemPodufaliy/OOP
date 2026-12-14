import pytest

from project.task_8_3.book import Book
from project.task_8_3.library import Library
from project.task_8_3.reader import Reader


def test_borrow_moves_book():
    book = Book("Kobzar")
    library = Library([book])
    reader = Reader("Ivan")

    reader.borrow(library, "Kobzar")

    assert reader.books == (book,)
    assert library.books == ()


def test_give_back():
    library = Library([Book("Kobzar")])
    reader = Reader("Ivan")
    reader.borrow(library, "Kobzar")

    reader.give_back(library, "Kobzar")

    assert reader.books == ()
    assert len(library.books) == 1


def test_books_live_without_library():
    book = Book("Kobzar")
    library = Library([book])

    del library

    assert book.title == "Kobzar"


def test_borrow_missing_book_fails():
    with pytest.raises(ValueError):
        Reader("Ivan").borrow(Library(), "Kobzar")
