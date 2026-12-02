
"""Звіти на основі шаблонного методу."""
from abc import ABC, abstractmethod


class Report(ABC):
    """Базовий клас звіту."""

    def build(self):
        """Формує звіт у фіксованому порядку."""
        return "\n".join([self.header(), *self.rows(), self.footer()])

    def header(self):
        return "=== ЗВІТ ==="

    @abstractmethod
    def rows(self):
        """Повертає рядки звіту."""
        raise NotImplementedError

    def footer(self):
        return "=== КІНЕЦЬ ==="


class SalesReport(Report):
    """Звіт про продажі."""

    def __init__(self, sales):
        if not isinstance(sales, dict):
            raise TypeError("Продажі мають бути словником")
        if any(not isinstance(k, str) or not isinstance(v, (int, float))
               or isinstance(v, bool) or v < 0 for k, v in sales.items()):
            raise ValueError("Некоректні дані продажів")
        self.sales = sales

    def rows(self):
        return [f"{name}: {amount:.2f}" for name, amount in self.sales.items()]

    def footer(self):
        return f"Разом: {sum(self.sales.values()):.2f}"


class InventoryReport(Report):
    """Звіт про залишки товарів."""

    def __init__(self, inventory):
        if not isinstance(inventory, dict):
            raise TypeError("Залишки мають бути словником")
        if any(not isinstance(k, str) or not isinstance(v, int)
               or isinstance(v, bool) or v < 0 for k, v in inventory.items()):
            raise ValueError("Кількість має бути невід'ємним цілим числом")
        self.inventory = inventory

    def rows(self):
        return [f"{name}: {count} шт." for name, count in self.inventory.items()]


if __name__ == "__main__":
    print(SalesReport({"Хліб": 120, "Молоко": 80}).build())
    print(InventoryReport({"Хліб": 5, "Молоко": 3}).build())

