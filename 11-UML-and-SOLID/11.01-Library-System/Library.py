
class Book:
    """Клас для зберігання інформації про книгу."""

    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author
        self.available = True


class Member:
    """Клас читача бібліотеки."""

    def __init__(self, name: str):
        self.name = name


class Loan:
    """Запис про видачу книги читачеві."""

    def __init__(self, member: Member, book: Book):
        self.member = member
        self.book = book


class Library:
    """Бібліотека керує книгами, читачами та журналом позик."""

    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []

    def add_book(self, book: Book):
        # Додаємо книгу до бібліотеки.
        self.books.append(book)

    def register(self, member: Member):
        # Реєструємо нового читача.
        if member not in self.members:
            self.members.append(member)

    def lend(self, member: Member, title: str) -> Loan:
        # Перевіряємо реєстрацію читача.
        if member not in self.members:
            raise ValueError("Читач не зареєстрований")

        # Шукаємо книгу за назвою.
        book = None

        for item in self.books:
            if item.title == title:
                book = item
                break

        if book is None:
            raise ValueError("Книгу не знайдено")

        # Перевіряємо доступність книги.
        if not book.available:
            raise ValueError("Книга вже видана")

        # Створюємо запис про позику.
        loan = Loan(member, book)

        self.loans.append(loan)
        book.available = False

        return loan

    def return_book(self, loan: Loan):
        # Перевіряємо, чи існує така позика.
        if loan not in self.loans:
            raise ValueError("Такої позики немає")

        if loan.book.available:
            raise ValueError("Книга вже повернута")

        loan.book.available = True
        self.loans.remove(loan)

