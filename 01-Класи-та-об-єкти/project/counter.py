class Counter:
    """Counter that never goes below zero."""

    def __init__(self):
        self._value = 0

    def increment(self):
        self._value += 1

    def decrement(self):
        if self._value > 0:
            self._value -= 1

    def reset(self):
        self._value = 0

    def value(self) -> int:
        return self._value
