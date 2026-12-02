
"""Комп'ютер та його складові."""


class Part:
    """Деталь створюється всередині Computer (композиція)."""

    def __init__(self, name, characteristic, price):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(characteristic, str) or not characteristic.strip():
            raise ValueError("Характеристика не може бути порожньою")
        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise ValueError("Ціна має бути невід'ємною")

        self.name = name
        self.characteristic = characteristic
        self.price = price

    def description(self):
        return f"{self.name}: {self.characteristic}, {self.price:.2f} грн"


class Computer:
    """Комп'ютер створює власні CPU, RAM і Disk (композиція)."""

    def __init__(self, cpu, ram, disk):
        self._parts = {
            "CPU": Part(*cpu),
            "RAM": Part(*ram),
            "Disk": Part(*disk)
        }

    def total_price(self):
        return sum(part.price for part in self._parts.values())

    def spec(self):
        return tuple(part.description() for part in self._parts.values())


if __name__ == "__main__":
    pc = Computer(
        ("Intel", "Core i5", 6000),
        ("Kingston", "16 GB", 1800),
        ("Samsung", "1 TB SSD", 2500)
    )
    print(pc.spec())
    print("Разом:", pc.total_price())

