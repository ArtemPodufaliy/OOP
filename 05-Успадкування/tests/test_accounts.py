import pytest

from project.task_5_5.account import Account
from project.task_5_5.checking_account import CheckingAccount
from project.task_5_5.savings_account import SavingsAccount


def test_account_cannot_go_negative():
    with pytest.raises(ValueError):
        Account(10).withdraw(20)


def test_add_interest():
    account = SavingsAccount(1000, 10)

    account.add_interest()

    assert account.balance == 1100


def test_overdraft():
    account = CheckingAccount(100, 50)

    account.withdraw(150)

    assert account.balance == -50
    assert isinstance(account, Account)


def test_overdraft_limit():
    with pytest.raises(ValueError):
        CheckingAccount(100, 50).withdraw(151)
