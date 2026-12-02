
"""Бібліотека, книги та читачі."""


class Book:
    """Книга існує незалежно від бібліотеки (агрегація)."""

    def __init__(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва книги не може бути порожньою")
        self.title = title


class Library:
    """Бібліотека зберігає незалежні книги (агрегація)."""

    def __init__(self):
        self._books = []

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Потрібен об'єкт Book")
        if book in self._books:
            raise ValueError("Книга вже є в бібліотеці")
        self._books.append(book)

    def take_book(self, title):
        for book in self._books:
            if book.title == title:
                self._books.remove(book)
                return book
        raise KeyError(title)

    def titles(self):
        return tuple(book.title for book in self._books)


class Reader:
    """Читач зберігає незалежні книги (агрегація)."""

    def __init__(self):
        self._borrowed = []

    def borrow(self, library, title):
        book = library.take_book(title)
        self._borrowed.append(book)
        return book

    def give_back(self, library, title):
        for book in self._borrowed:
            if book.title == title:
                self._borrowed.remove(book)
                library.add_book(book)
                return
        raise KeyError(title)

    def borrowed_titles(self):
        return tuple(book.title for book in self._borrowed)


if __name__ == "__main__":
    library = Library()
    library.add_book(Book("Кобзар"))

    reader = Reader()
    reader.borrow(library, "Кобзар")
    print(reader.borrowed_titles())

