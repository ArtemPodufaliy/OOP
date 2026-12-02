
"""Тести до задачі 3.1."""

import unittest

from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):
    """Тести класу BankAccount."""

    def test_initial_balance(self):
        account = BankAccount("Іван", 1000)
        self.assertEqual(account.balance, 1000)

    def test_deposit(self):
        account = BankAccount("Іван", 1000)
        account.deposit(500)
        self.assertEqual(account.balance, 1500)

    def test_withdraw(self):
        account = BankAccount("Іван", 1000)
        account.withdraw(300)
        self.assertEqual(account.balance, 700)

    def test_invalid_deposit(self):
        account = BankAccount("Іван", 1000)

        with self.assertRaises(ValueError):
            account.deposit(-100)

    def test_withdraw_more_than_balance(self):
        account = BankAccount("Іван", 100)

        with self.assertRaises(ValueError):
            account.withdraw(200)

    def test_history_copy(self):
        account = BankAccount("Іван", 1000)
        account.deposit(100)

        operations = account.history()
        operations.clear()

        self.assertEqual(len(account.history()), 1)

    def test_balance_read_only(self):
        account = BankAccount("Іван", 1000)

        with self.assertRaises(AttributeError):
            account.balance = 500


if __name__ == "__main__":
    unittest.main()
