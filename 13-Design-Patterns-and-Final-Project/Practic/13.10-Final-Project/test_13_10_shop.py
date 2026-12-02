
import unittest

from task_13_10_shop import (
    ProductFactory,
    Cart,
    TenPercentDiscount,
    PackagingDecorator,
    AddProductCommand,
    History,
)


class TestShop(unittest.TestCase):

    def test_product_factory(self):
        book = ProductFactory.create("book", "Python", 500)
        self.assertEqual(book.total_price(), 535)

    def test_electronics_vat(self):
        phone = ProductFactory.create("electronics", "Phone", 10000)
        self.assertEqual(phone.total_price(), 12000)

    def test_cart_add(self):
        cart = Cart()
        book = ProductFactory.create("book", "Python", 500)
        cart.add(book)
        self.assertEqual(len(cart.products), 1)

    def test_discount(self):
        discount = TenPercentDiscount()
        self.assertEqual(discount.apply(1000), 900)

    def test_packaging(self):
        order = type(
            "Order", (), {"total": lambda self: 100}
        )()
        packaged = PackagingDecorator(order, 30)
        self.assertEqual(packaged.total(), 130)

    def test_undo_and_redo(self):
        cart = Cart()
        book = ProductFactory.create("book", "Python", 500)
        history = History()

        history.execute(AddProductCommand(cart, book))
        self.assertEqual(len(cart.products), 1)

        history.undo()
        self.assertEqual(len(cart.products), 0)

        history.redo()
        self.assertEqual(len(cart.products), 1)


if __name__ == "__main__":
    unittest.main()
