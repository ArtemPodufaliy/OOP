
import unittest
from library import Book, Library, Reader


class TestLibrary(unittest.TestCase):
    def test_borrow_and_return(self):
        library = Library()
        library.add_book(Book("Кобзар"))
        reader = Reader()

        reader.borrow(library, "Кобзар")
        self.assertEqual(reader.borrowed_titles(), ("Кобзар",))

        reader.give_back(library, "Кобзар")
        self.assertEqual(library.titles(), ("Кобзар",))

    def test_missing_book(self):
        with self.assertRaises(KeyError):
            Reader().borrow(Library(), "Немає")

    def test_book_survives_library_deletion(self):
        book = Book("Тигролови")
        library = Library()
        library.add_book(book)

        del library
        self.assertEqual(book.title, "Тигролови")

    def test_wrong_object(self):
        with self.assertRaises(TypeError):
            Library().add_book("Книга")


if __name__ == "__main__":
    unittest.main()
