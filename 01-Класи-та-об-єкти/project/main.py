from project.book import Book
from project.car import Car
from project.counter import Counter
from project.library import Library
from project.light_switch import LightSwitch
from project.point import Point
from project.product import Product
from project.rectangle import Rectangle
from project.stack import Stack
from project.student import Student


def show_shapes():
    first, second = Point(0, 0), Point(3, 4)
    print(first.distance_to(second), first.is_origin())

    square, rectangle = Rectangle(2, 2), Rectangle(2, 5)
    print(square.area(), rectangle.area())


def show_state():
    first, second = Counter(), Counter()
    first.increment()
    print(first.value(), second.value())

    kitchen, hall = LightSwitch(), LightSwitch()
    kitchen.toggle()
    print(kitchen.is_on(), hall.is_on())

    numbers, empty = Stack(), Stack()
    numbers.push(7)
    print(numbers.peek(), empty.peek())


def show_library():
    first = Book("Kobzar", "Shevchenko", 200)
    second = Book("Zakhar Berkut", "Franko", 250)
    first.read(50)
    print(first.progress(), second.progress())

    library = Library()
    library.add(first)
    library.add(second)
    print(library.total_pages(), library.longest().title)
    print(Library().total_pages())


def show_others():
    first, second = Student("Koval"), Student("Bondar")
    first.add_grade(90)
    second.add_grade(55)
    print(first.has_debt(), second.has_debt())

    pen, bag = Product("Pen", 20), Product("Bag", 500, 10)
    print(pen.total(3), bag.final_price())

    car, truck = Car("Skoda", 50, 7), Car("MAN", 300, 30)
    car.refuel(20)
    print(car.drive(100), truck.drive(100))


if __name__ == "__main__":
    show_shapes()
    show_state()
    show_library()
    show_others()
