"""Інтервал із перевіркою внутрішнього стану."""


class InvariantError(Exception):
    """Виняток при порушенні інваріанта."""


class Interval:
    """Інтервал, у якому нижня межа не більша за верхню."""

    def __init__(self, lo, hi):
        """Створює інтервал із перевіркою меж."""
        if lo > hi:
            raise InvariantError("Нижня межа більша за верхню")

        self.lo = lo
        self.hi = hi

    def shift(self, d):
        """Зсуває обидві межі на задане значення."""
        new_lo = self.lo + d
        new_hi = self.hi + d

        if new_lo > new_hi:
            raise InvariantError("Неправильні межі інтервалу")

        self.lo = new_lo
        self.hi = new_hi

    def widen(self, k):
        """Розширює інтервал в обидві сторони."""
        if k < 0:
            raise InvariantError("Значення розширення не може бути від'ємним")

        new_lo = self.lo - k
        new_hi = self.hi + k

        if new_lo > new_hi:
            raise InvariantError("Порушено інваріант інтервалу")

        self.lo = new_lo
        self.hi = new_hi

    def set_lo(self, x):
        """Змінює нижню межу інтервалу."""
        if x > self.hi:
            raise InvariantError("Нижня межа не може бути більшою за верхню")

        self.lo = x
