
"""Завдання 12.4. Принцип Low Coupling."""


class City:
    """Зберігає назву міста."""

    def __init__(self, name):
        self.name = name


class Address:
    """Зберігає адресу та інформацію про місто."""

    def __init__(self, street, city):
        self.street = street
        self._city = city

    def city_name(self):
        """Повертає назву міста."""
        return self._city.name


class Customer:
    """Зберігає дані клієнта."""

    def __init__(self, name, address):
        self.name = name
        self._address = address

    def city_name(self):
        """Повертає місто клієнта."""
        return self._address.city_name()


class Shipping:
    """Low Coupling: працює через метод city_name()."""

    def cost(self, customer):
        """Розраховує вартість доставки."""
        prices = {
            "Умань": 50,
            "Київ": 100,
            "Львів": 150
        }

        return prices.get(customer.city_name(), 200)


class AnotherCustomer:
    """Інший клієнт із власним містом."""

    def city_name(self):
        return "Київ"


if __name__ == "__main__":
    city = City("Умань")
    address = Address("Центральна", city)
    customer = Customer("Артем", address)

    shipping = Shipping()

    print("=== Розрахунок доставки ===")

    print("Клієнт:", customer.name)
    print("Адреса:", address.street)
    print("Місто:", customer.city_name())
    print("Вартість доставки:", shipping.cost(customer), "грн")

    another = AnotherCustomer()

    print("\n=== Інший клієнт ===")
    print("Місто:", another.city_name())
    print("Вартість доставки:", shipping.cost(another), "грн")

    print("\nПеревірка результатів:")

    assert customer.city_name() == "Умань"
    assert shipping.cost(customer) == 50
    assert shipping.cost(another) == 100

    print("Усі перевірки пройдено успішно!")
