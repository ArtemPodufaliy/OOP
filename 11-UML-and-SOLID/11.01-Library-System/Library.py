
class Book:
    """Клас книги."""

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Member:
    """Клас читача."""

    def __init__(self, name):
        self.name = name


class Loan:
    """Клас запису про видачу книги."""

    def __init__(self, member, book):
        self.member = member
        self.book = book


class Library:
    """Клас бібліотеки."""

    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []

    def add_book(self, book):
        self.books.append(book)
        print("Книгу додано:", book.title)

    def register(self, member):
        if member not in self.members:
            self.members.append(member)
            print("Читача зареєстровано:", member.name)

    def lend(self, member, title):
        # Перевіряємо, чи зареєстрований читач.
        if member not in self.members:
            raise ValueError("Читач не зареєстрований")

        # Шукаємо книгу.
        book = None

        for item in self.books:
            if item.title == title:
                book = item
                break

        if book is None:
            raise ValueError("Книгу не знайдено")

        if not book.available:
            raise ValueError("Книга вже видана")

        # Створюємо запис про позику.
        loan = Loan(member, book)
        self.loans.append(loan)
        book.available = False

        print("Книгу видано:", book.title)
        return loan

    def return_book(self, loan):
        if loan not in self.loans:
            raise ValueError("Позики не існує")

        loan.book.available = True
        self.loans.remove(loan)

        print("Книгу повернуто:", loan.book.title)


# Перевірка роботи програми.
if __name__ == "__main__":
    library = Library()

    book = Book("Python", "John Smith")
    member = Member("Artem")

    library.add_book(book)
    library.register(member)

    loan = library.lend(member, "Python")

    print("Кількість позик:", len(library.loans))

    library.return_book(loan)

    print("Книга доступна:", book.available)
    print("Кількість позик:", len(library.loans))
