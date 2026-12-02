
class Fibonacci:
    """Ітератор для отримання чисел Фібоначчі."""

    def __init__(self, count):
        self.count = count
        self.current = 0
        self.previous = 0
        self.next_number = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.count:
            raise StopIteration

        result = self.previous
        self.previous = self.next_number
        self.next_number = result + self.next_number
        self.current += 1

        return result


class Countdown:
    """Ітератор зворотного відліку."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 1:
            raise StopIteration

        result = self.current
        self.current -= 1
        return result

