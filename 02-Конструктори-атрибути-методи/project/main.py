from project.config import Config
from project.date import Date
from project.employee import Employee
from project.math_utils import MathUtils
from project.money import Money
from project.person import Person
from project.pizza import Pizza
from project.registry import Registry
from project.temperature import Temperature
from project.ticket import Ticket


def show_factories():
    """Show class and static methods."""
    body = Temperature.from_fahrenheit(98.6)
    ice = Temperature.from_kelvin(273.15)
    print(round(body.celsius, 1), ice.to_fahrenheit())

    today = Date.from_string("2026-02-10")
    leap_day = Date(2024, 2, 29)
    print(today.days_in_month(), leap_day.days_in_month())

    print(Money.from_float(12.5), Money.from_string("99.99"))

    first = Person.from_full_name("Іван Коваль")
    second = Person("Олена", "Бондар")
    print(first.initials(), second.full_name())


def show_class_attributes():
    """Show work of class attributes."""
    first, second = Employee("Ivan"), Employee("Olena", 20000)
    first.raise_salary(10)
    print(first.salary, second.salary, Employee.count)

    dark, usual = Config(), Config()
    dark.set("theme", "dark")
    print(dark.get("theme"), usual.get("theme"))

    print(Ticket().id, Ticket().id, Ticket.created())

    Registry("first")
    Registry("second")
    print(len(Registry.all()), Registry.find("second").name)


def show_others():
    """Show the remaining classes."""
    print(MathUtils.gcd(48, 18), MathUtils.is_prime(7))
    print(MathUtils.factorial(5), MathUtils.fibonacci(10))

    margherita = Pizza().add("cheese")
    hawaiian = Pizza(40).add("ham").add("pineapple")
    print(margherita.price(), hawaiian.price())


if __name__ == "__main__":
    show_factories()
    show_class_attributes()
    show_others()
