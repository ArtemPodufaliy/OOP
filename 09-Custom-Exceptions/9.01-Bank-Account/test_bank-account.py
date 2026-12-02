"""Тести банківського рахунку."""

import pytest

from ch09_exceptions.task_09_1 import (
    Account,
    BankError,
    InsufficientFundsError,
    AccountClosedError
)


def test_deposit():
    """Перевіряє поповнення рахунку."""
    account = Account(100)
    account.deposit(50)

    assert account.balance == 150


def test_insufficient_funds():
    """Перевіряє помилку недостатніх коштів."""
    account = Account(100)

    with pytest.raises(InsufficientFundsError) as error:
        account.withdraw(200)

    assert error.value.balance == 100
    assert error.value.needed == 200


def test_closed_account():
    """Перевіряє роботу із закритим рахунком."""
    account = Account(100)
    account.close()

    with pytest.raises(AccountClosedError):
        account.deposit(50)


def test_bank_error_catches_all():
    """Перевіряє спільний базовий виняток."""
    account = Account(100)
    account.close()

    with pytest.raises(BankError):
        account.withdraw(10)
