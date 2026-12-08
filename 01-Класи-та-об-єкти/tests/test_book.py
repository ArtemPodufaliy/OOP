import pytest

from project.book import Book


def test_read_does_not_go_past_last_page():
    book = Book("Title", "Author", 100)

    book.read(150)

    assert book.current_page == 100
    assert book.is_finished()


def test_progress_returns_percentage():
    book = Book("Title", "Author", 200)

    book.read(50)

    assert book.progress() == 25


def test_read_negative_raises_error():
    book = Book("Title", "Author", 100)

    with pytest.raises(ValueError):
        book.read(-1)
