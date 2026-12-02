
"""Тести до задачі 1.10."""
import unittest

from ch01_classes.book import Book
from ch01_classes.library import Library


class TestLibrary(unittest.TestCase):
    """Тести класу Library."""

    def setUp(self):
        """Створення тестових книг і бібліотеки."""
        self.book1 = Book("Кобзар", "Тарас Шевченко", 300)
        self.book2 = Book("Лісова пісня", "Леся Українка", 200)
        self.library = Library()

    def test_add_book(self):
        """Додавання книги."""
        self.library.add_book(self.book1)
        self.assertEqual(len(self.library.books), 1)

    def test_find_book(self):
        """Пошук книги за автором."""
        self.library.add_book(self.book1)
        result = self.library.find("Тарас Шевченко")
        self.assertEqual(result, self.book1)

    def test_total_pages(self):
        """Підрахунок сторінок усіх книг."""
        self.library.add_book(self.book1)
        self.library.add_book(self.book2)
        self.assertEqual(self.library.total_pages(), 500)

    def test_longest_book(self):
        """Пошук найдовшої книги."""
        self.library.add_book(self.book1)
        self.library.add_book(self.book2)
        self.assertEqual(self.library.longest(), self.book1)


if __name__ == "__main__":
    unittest.main()
