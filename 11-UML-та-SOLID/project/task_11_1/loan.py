from dataclasses import dataclass

from project.task_11_1.book import Book
from project.task_11_1.member import Member


@dataclass(frozen=True)
class Loan:
    """Record about a lent book."""

    member: Member
    book: Book
