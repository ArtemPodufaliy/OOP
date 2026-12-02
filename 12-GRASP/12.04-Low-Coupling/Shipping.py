"""Завдання 12.4. Принцип Low Coupling."""


class City:
    """Зберігає назву міста."""

    def __init__(self, name):
        self.name = name


class Address:
    """Зберігає адресу та надає назву міста."""

    def __init__(self, street, city):
        self.street = street
        self._city = city

    def city_name(self):
        """Повертає назву міста."""
        return self._city.name


class Customer:
    """Клієнт делегує отримання міста своїй адресі."""

    def __init__(self, name, address):
        self.name = name
        self._address = address

    def city_name(self):
        """Повертає місто клієнта."""
        return self._address.city_name()


class Shipping:
    """Low Coupling: служба доставки працює через city_name()."""

    def cost(self, customer):
        """Розраховує вартість доставки."""
        prices = {
            "Умань": 50,
            "Київ": 100,
            "Львів": 150
        }
        return prices.get(customer.city_name(), 200)


if __name__ == "__main__":
    city = City("Умань")
    address = Address("Центральна", city)
    customer = Customer("Артем", address)
    shipping = Shipping()

    assert customer.city_name() == "Умань"
    assert shipping.cost(customer) == 50

    class AnotherCustomer:
        def city_name(self):
            return "Київ"

    assert shipping.cost(AnotherCustomer()) == 100

    print("Завдання 12.4 виконано")
