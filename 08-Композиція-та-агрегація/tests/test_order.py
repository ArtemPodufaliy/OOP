import pytest

from project.task_8_5.order import Order
from project.task_8_5.product import Product


def test_same_products_are_merged():
    pen = Product("Pen", 20)
    order = Order()

    order.add(pen, 1)
    order.add(pen, 2)

    assert len(order.lines()) == 1
    assert order.lines()[0].qty == 3


def test_total():
    order = Order()
    order.add(Product("Pen", 20), 2)
    order.add(Product("Bag", 500), 1)

    assert order.total() == 540


def test_incorrect_quantity_fails():
    with pytest.raises(ValueError):
        Order().add(Product("Pen", 20), 0)
