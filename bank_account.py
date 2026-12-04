class BankAccount:
    """Represents a bank account with deposit, withdrawal and balance checking functionality."""

    def __init__(self, account_holder, balance=0):
        """Initialises a bank account with an account holder and starting balance."""
        self.account_holder = account_holder
        self.balance = balance

    def get_balance(self):
        """Returns the current account balance."""
        return self.balance

    def deposit(self, amount):
        """Deposits a valid amount and returns whether it was successful."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            return False

        if amount <= 0:
            return False

        self.balance += amount
        return True

    def withdraw(self, amount):
        """Withdraws an amount if sufficient funds are available and the amount is valid."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            return False

        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        return True