import unittest
from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):

    def test_initial_balance(self):
        account = BankAccount("John", 100)
        self.assertEqual(account.get_balance(), 100)


    def test_deposit(self):
        account = BankAccount("John", 100)
        account.deposit(50)
        self.assertEqual(account.get_balance(), 150)

    def test_withdraw(self):
        account = BankAccount("John", 100)
        account.withdraw(30)
        self.assertEqual(account.get_balance(), 70)

    def test_insufficient_funds(self):
        account = BankAccount("John", 100)
        self.assertFalse(account.withdraw(200))
        self.assertEqual(account.get_balance(), 100)

    def test_negative_deposit(self):
        account = BankAccount("John", 100)
        self.assertFalse(account.deposit(-50))
        self.assertEqual(account.get_balance(), 100)

    def test_negative_withdrawal(self):
        account = BankAccount("John", 100)
        self.assertFalse(account.withdraw(-20))
        self.assertEqual(account.get_balance(), 100)

    def test_invalid_amount(self):
        account = BankAccount("John", 100)
        self.assertFalse(account.deposit("hello"))

    def test_zero_deposit(self):
        account = BankAccount("John", 100)
        self.assertFalse(account.deposit(0))

    def test_invalid_withdrawal(self):
        account = BankAccount("John", 100)
        self.assertFalse(account.withdraw("hello"))
        self.assertEqual(account.get_balance(), 100)