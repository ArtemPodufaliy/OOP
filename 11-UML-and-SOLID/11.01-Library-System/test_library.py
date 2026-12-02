
import unittest

from library import Book, Member, Library, Loan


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

    def test_book_not_found(self):
        with self.assertRaises(ValueError):
            self.library.lend(self.member, "Java")

    def test_member_not_registered(self):
        other = Member("Ivan")

        with self.assertRaises(ValueError):
            self.library.lend(other, "Python")

    def test_book_already_lent(self):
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
