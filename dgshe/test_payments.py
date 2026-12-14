import pytest

from project.task_6_4.card import Card
from project.task_6_4.cheapest import cheapest
from project.task_6_4.crypto import Crypto
from project.task_6_4.paypal import PayPal


@pytest.mark.parametrize("method, fee", [
    (Card(), 15), (PayPal(), 35), (Crypto(), 5),
])
def test_pay(method, fee):
    assert method.pay(1000) == (1000 + fee, fee)


def test_cheapest():
    crypto = Crypto()

    assert cheapest([Card(), crypto, PayPal()], 100) is crypto


def test_incorrect_amount_fails():
    with pytest.raises(ValueError):
        Card().pay(0)
