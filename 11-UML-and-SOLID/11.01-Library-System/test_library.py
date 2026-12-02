
import unittest

from library import Book, Member, Loan, Library


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.book = Book("Python", "John Smith")
        self.member = Member("Artem")

        self.library.add_book(self.book)
        self.library.register(self.member)

    def test_lend_book(self):
        loan = self.library.lend(self.member, "Python")

        self.assertIsInstance(loan, Loan)
        self.assertFalse(self.book.available)
        self.assertEqual(len(self.library.loans), 1)

    def test_lend_missing_book(self):
        with self.assertRaises(ValueError):
            self.library.lend(self.member, "Java")

    def test_lend_unregistered_member(self):
        other = Member("Ivan")

        with self.assertRaises(ValueError):
            self.library.lend(other, "Python")

    def test_lend_already_borrowed_book(self):
        self.library.lend(self.member, "Python")

        with self.assertRaises(ValueError):
            self.library.lend(self.member, "Python")

    def test_return_book(self):
        loan = self.library.lend(self.member, "Python")

        self.library.return_book(loan)

        self.assertTrue(self.book.available)
        self.assertEqual(len(self.library.loans), 0)


if __name__ == "__main__":
    unittest.main()
