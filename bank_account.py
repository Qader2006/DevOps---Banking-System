import logging

logging.basicConfig(
    filename="banking.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class BankAccount:
    """Represents a bank account with basic banking functionality."""

    def __init__(self, account_holder, balance=0):
        """Initialises an account with a holder and starting balance."""
        self.account_holder = account_holder
        self.balance = balance

    def get_balance(self):
        """Returns the current account balance."""
        return self.balance

    def deposit(self, amount):
        """Deposits a valid amount and returns whether it was successful."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            logging.warning("Deposit failed: Invalid input type")
            return False

        if amount <= 0:
            logging.warning("Deposit failed: Invalid amount")
            return False

        self.balance += amount
        logging.info("Deposit successful")
        return True

    def withdraw(self, amount):
        """Withdraws a valid amount if sufficient funds are available."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            logging.warning("Withdrawal failed: Invalid input type")
            return False

        if amount <= 0 or amount > self.balance:
            logging.warning("Withdrawal failed: Invalid amount or funds")
            return False

        self.balance -= amount
        logging.info("Withdrawal successful")
        return True
