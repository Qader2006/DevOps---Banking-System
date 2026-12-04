class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def get_balance(self):
        return self.balance

    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            return False

        if amount <= 0:
            return False

        self.balance += amount
        return True

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            return False

        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        return True