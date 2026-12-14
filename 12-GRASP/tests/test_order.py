import pytest

from project.task_12_1.order import Order
from project.task_12_1.order_line import OrderLine
from project.task_12_1.product import Product


def test_subtotal():
    assert OrderLine(Product("Pen", 20), 3).subtotal() == 60


def test_total_with_discount():
    order = Order(10)
    order.add(Product("Pen", 20), 5)

    assert order.total() == 90


def test_empty_order():
    assert Order().total() == 0


def test_incorrect_discount_fails():
    with pytest.raises(ValueError):
        Order(101)
