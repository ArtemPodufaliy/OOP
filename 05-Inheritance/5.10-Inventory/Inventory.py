
"""Класи предметів та інвентар для гри."""


class Item:
    """Базовий клас ігрового предмета."""

    def __init__(self, name, weight):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва предмета не може бути порожньою")

        if (not isinstance(weight, (int, float))
                or isinstance(weight, bool) or weight < 0):
            raise ValueError("Вага не може бути від'ємною")

        self.name = name.strip()
        self.weight = weight


class Weapon(Item):
    """Зброя, яка має показник шкоди."""

    def __init__(self, name, weight, damage):
        super().__init__(name, weight)

        if not isinstance(damage, (int, float)) or isinstance(damage, bool) or damage < 0:
            raise ValueError("Шкода не може бути від'ємною")

        self.damage = damage


class Potion(Item):
    """Зілля, яке відновлює здоров'я."""

    def __init__(self, name, weight, healing):
        super().__init__(name, weight)

        if not isinstance(healing, (int, float)) or isinstance(healing, bool) or healing < 0:
            raise ValueError("Лікування не може бути від'ємним")

        self.healing = healing


class Armor(Item):
    """Броня з показником захисту."""

    def __init__(self, name, weight, defense):
        super().__init__(name, weight)

        if not isinstance(defense, (int, float)) or isinstance(defense, bool) or defense < 0:
            raise ValueError("Захист не може бути від'ємним")

        self.defense = defense


class Inventory:
    """Зберігає предмети гравця."""

    def __init__(self):
        self.items = []

    def add(self, item):
        """Додає предмет до інвентарю."""
        if not isinstance(item, Item):
            raise ValueError("Можна додавати тільки ігрові предмети")

        self.items.append(item)

    def total_weight(self):
        """Обчислює загальну вагу предметів."""
        return sum(item.weight for item in self.items)

    def of_type(self, cls):
        """Повертає предмети вказаного типу."""
        if not isinstance(cls, type):
            raise ValueError("Потрібно передати клас")

        return [item for item in self.items if isinstance(item, cls)]

    def strongest_weapon(self):
        """Повертає зброю з найбільшою шкодою."""
        weapons = self.of_type(Weapon)

        if not weapons:
            return None

        return max(weapons, key=lambda weapon: weapon.damage)


if __name__ == "__main__":
    inventory = Inventory()

    inventory.add(Weapon("Меч", 3, 50))
    inventory.add(Potion("Зілля здоров'я", 1, 30))
    inventory.add(Armor("Щит", 5, 20))
    inventory.add(Weapon("Сокира", 4, 70))

    print("Загальна вага:", inventory.total_weight())
    print("Кількість зброї:", len(inventory.of_type(Weapon)))

    weapon = inventory.strongest_weapon()

    if weapon:
        print("Найсильніша зброя:", weapon.name)

