import pytest

from project.product import Product


def test_final_price_uses_discount():
    product = Product("Bag", 200, 25)

    assert product.final_price() == 150


def test_total_multiplies_price():
    assert Product("Pen", 20).total(3) == 60


def test_incorrect_discount_raises_error():
    product = Product("Pen", 20)

    with pytest.raises(ValueError):
        product.set_discount(101)
