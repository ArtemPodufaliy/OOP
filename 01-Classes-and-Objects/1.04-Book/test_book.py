
"""Тести до задачі 1.4."""
import unittest

from ch01_classes.book import Book


class TestBook(unittest.TestCase):
    """Тести класу Book."""

    def test_initial_progress(self):
        """На початку книга не прочитана."""
        b = Book("Кобзар", "Шевченко", 300)
        self.assertEqual(b.progress(), 0)

    def test_read_pages(self):
        """Перевірка прочитаних сторінок."""
        b = Book("Кобзар", "Шевченко", 300)
        b.read(50)
        self.assertEqual(b.read_pages, 50)

    def test_progress(self):
        """Перевірка прогресу читання."""
        b = Book("Кобзар", "Шевченко", 100)
        b.read(50)
        self.assertEqual(b.progress(), 50)

    def test_finished(self):
        """Перевірка завершення читання."""
        b = Book("Кобзар", "Шевченко", 100)
        b.read(100)
        self.assertTrue(b.is_finished())


if __name__ == "__main__":
    unittest.main()
