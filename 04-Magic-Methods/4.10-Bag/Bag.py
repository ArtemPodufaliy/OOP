
"""Клас для роботи з мультимножиною."""


class Bag:
    """Зберігає елементи та кількість їх повторень."""

    def __init__(self, items=None):
        if items is None:
            items = {}

        if not isinstance(items, dict):
            raise ValueError("Потрібно передати словник")

        for item, count in items.items():
            if not isinstance(item, str) or not item:
                raise ValueError("Назва елемента не може бути порожньою")

            if not isinstance(count, int) or isinstance(count, bool) or count < 0:
                raise ValueError("Кількість повинна бути невід'ємним цілим числом")

        # Зберігаємо тільки елементи, які мають кількість більше нуля
        self.items = {item: count for item, count in items.items() if count > 0}

    def __str__(self):
        return str(self.items)

    def __repr__(self):
        return f"Bag({self.items!r})"

    def __getitem__(self, item):
        # Якщо елемента немає, повертаємо нуль
        return self.items.get(item, 0)

    def __setitem__(self, item, count):
        if not isinstance(item, str) or not item:
            raise ValueError("Назва елемента не може бути порожньою")

        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            raise ValueError("Кількість повинна бути невід'ємним цілим числом")

        if count == 0:
            self.items.pop(item, None)
        else:
            self.items[item] = count

    def __len__(self):
        # Повертаємо загальну кількість усіх елементів
        return sum(self.items.values())

    def __contains__(self, item):
        return self.items.get(item, 0) > 0

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        result = self.items.copy()

        # Додаємо кількість однакових елементів
        for item, count in other.items.items():
            result[item] = result.get(item, 0) + count

        return Bag(result)

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        return self.items == other.items

    def __iter__(self):
        # Повертаємо кожен елемент стільки разів, скільки він зустрічається
        for item, count in self.items.items():
            for _ in range(count):
                yield item


if __name__ == "__main__":
    first = Bag({"a": 2, "b": 1})
    second = Bag({"a": 1, "c": 2})

    print("Перша мультимножина:", first)
    print("Кількість елементів:", len(first))
    print("Кількість a:", first["a"])
    print("Об'єднання:", first + second)
    print("Елементи з повторами:", list(first))

