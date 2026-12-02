
"""Тести для банківських рахунків."""

import unittest

from account import Account, SavingsAccount, CheckingAccount


class TestAccount(unittest.TestCase):

    def test_withdraw(self):
        account = Account(1000)

        account.withdraw(300)

        self.assertEqual(account.balance, 700)

    def test_savings_interest(self):
        account = SavingsAccount(1000, 5)

        account.add_interest()

        self.assertEqual(account.balance, 1050)

    def test_checking_overdraft(self):
        account = CheckingAccount(500, 300)

        account.withdraw(700)

        self.assertEqual(account.balance, -200)

    def test_overdraft_limit(self):
        account = CheckingAccount(500, 300)

        with self.assertRaises(ValueError):
            account.withdraw(900)

    def test_inheritance(self):
        account = SavingsAccount(1000, 5)

        self.assertIsInstance(account, SavingsAccount)
        self.assertIsInstance(account, Account)

    def test_invalid_balance(self):
        with self.assertRaises(ValueError):
            Account(-100)


if __name__ == "__main__":
    unittest.main()
