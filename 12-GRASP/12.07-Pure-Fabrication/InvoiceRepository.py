"""Завдання 12.7. Принцип Pure Fabrication."""


class Invoice:
    """Зберігає дані рахунку."""

    def __init__(self, number, amount):
        self.number = number
        self.amount = amount


class InvoiceRepository:
    """Pure Fabrication: окремий клас відповідає за збереження рахунків."""

    def __init__(self):
        self._invoices = {}

    def save(self, invoice):
        """Зберігає або замінює рахунок."""
        self._invoices[invoice.number] = invoice

    def find(self, number):
        """Шукає рахунок за номером."""
        return self._invoices.get(number)

    def total_amount(self):
        """Повертає загальну суму рахунків."""
        return sum(invoice.amount for invoice in self._invoices.values())


if __name__ == "__main__":
    repository = InvoiceRepository()
    repository.save(Invoice("001", 200))
    repository.save(Invoice("002", 300))

    assert repository.find("001").amount == 200
    assert repository.find("003") is None
    assert repository.total_amount() == 500

    print("Завдання 12.7 виконано")
