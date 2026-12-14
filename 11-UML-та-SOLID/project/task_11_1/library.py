from project.task_11_1.book import Book
from project.task_11_1.library_error import LibraryError
from project.task_11_1.loan import Loan
from project.task_11_1.member import Member


class Library:
    """Aggregates books and members, owns the loans."""

    def __init__(self):
        self._books: list[Book] = []
        self._members: list[Member] = []
        self._loans: list[Loan] = []

    def add_book(self, book: Book):
        self._books.append(book)

    def register(self, member: Member):
        self._members.append(member)

    def lend(self, member: Member, title: str) -> Loan:
        if member not in self._members:
            raise LibraryError("Member is not registered.")

        loan = Loan(member, self._find_available(title))
        loan.book.mark_lent()
        self._loans.append(loan)

        return loan

    def return_book(self, loan: Loan):
        if loan not in self._loans:
            raise LibraryError("There is no such loan.")

        self._loans.remove(loan)
        loan.book.mark_returned()

    def _find_available(self, title: str) -> Book:
        for book in self._books:
            if book.title == title and book.available:
                return book

        raise LibraryError("There is no available book.")
