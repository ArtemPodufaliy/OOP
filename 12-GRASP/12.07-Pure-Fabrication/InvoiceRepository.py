
"""Завдання 12.7. Принцип Pure Fabrication."""


class Invoice:
    """Зберігає дані рахунку."""

    def __init__(self, number, amount):
        self.number = number
        self.amount = amount


class InvoiceRepository:
    """Pure Fabrication: відповідає за збереження рахунків."""

    def __init__(self):
        self._invoices = {}

    def save(self, invoice):
        """Зберігає рахунок."""
        self._invoices[invoice.number] = invoice

    def find(self, number):
        """Шукає рахунок за номером."""
        return self._invoices.get(number)

    def total_amount(self):
        """Обчислює загальну суму рахунків."""
        return sum(
            invoice.amount
            for invoice in self._invoices.values()
        )

    def show_all(self):
        """Показує всі збережені рахунки."""
        if not self._invoices:
            print("Рахунків немає")
            return

        for invoice in self._invoices.values():
            print(
                f"Рахунок №{invoice.number} - "
                f"{invoice.amount} грн"
            )


if __name__ == "__main__":
    repository = InvoiceRepository()

    repository.save(Invoice("001", 200))
    repository.save(Invoice("002", 300))
    repository.save(Invoice("003", 150))

    print("=== Список рахунків ===")
    repository.show_all()

    print("\n=== Пошук рахунку ===")

    invoice = repository.find("001")

    if invoice:
        print("Знайдено рахунок:", invoice.number)
        print("Сума:", invoice.amount, "грн")
    else:
        print("Рахунок не знайдено")

    print("\n=== Пошук відсутнього рахунку ===")

    invoice = repository.find("005")

    if invoice is None:
        print("Рахунок №005 не знайдено")

    print("\n=== Загальна сума ===")
    print(repository.total_amount(), "грн")

    print("\n=== Перевірка результатів ===")

    assert repository.find("001").amount == 200
    assert repository.find("003").amount == 150
    assert repository.find("005") is None
    assert repository.total_amount() == 650

    print("Усі перевірки пройдено успішно!")
