
def even_numbers(start, end):
    """Повертає парні числа в заданому діапазоні."""
    for number in range(start, end + 1):
        if number % 2 == 0:
            yield number


def squares(numbers):
    """Повертає квадрати чисел."""
    for number in numbers:
        yield number ** 2


def chunks(items, size):
    """Розбиває список на частини заданого розміру."""
    if size <= 0:
        raise ValueError("Розмір частини повинен бути більшим за нуль")

    for index in range(0, len(items), size):
        yield items[index:index + size]

