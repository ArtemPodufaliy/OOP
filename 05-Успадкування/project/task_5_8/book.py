from project.task_5_8.eq_mixin import EqMixin
from project.task_5_8.repr_mixin import ReprMixin


class Book(ReprMixin, EqMixin):
    """Book with a title and an author."""

    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author
