
"""Послідовність зворотного відліку."""
from collections.abc import Sequence


class Countdown(Sequence):
    """Послідовність від n до 1."""

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n має бути невід'ємним цілим числом")
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        # Sequence самостійно додає стандартні методи
        values = range(self.n, 0, -1)
        return values[index]


if __name__ == "__main__":
    countdown = Countdown(5)
    print(list(countdown))
    print(3 in countdown, countdown.index(2), countdown.count(4))

