class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance


    def get_balance(self):
        return self.balance


    def deposit(self, amount):
        self.balance += amount