class InsufficientBalanceError(Exception):
    """Raised when trying to withdraw more than the available balance."""


class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(f"Amount not valid: {amount}. It must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError(f"Amount not valid: {amount}. It must be positive.")
        if amount > self._balance:
            raise InsufficientBalanceError(
                f"Requested {amount}, available {self._balance}."
            )
        self._balance -= amount

    def balance(self):
        return self._balance

    def transfer(self, other_account, amount):
        if not isinstance(other_account, BankAccount):
            raise TypeError("The other account must be a BankAccount instance.")
        self.withdraw(amount)
        other_account.deposit(amount)


if __name__ == "__main__":
    account = BankAccount("Domenico")

    account.deposit(100)
    account.withdraw(40)
    assert account.balance() == 60

    try:
        account.deposit(-50)
    except ValueError as e:
        print(f"Error: {e}")

    try:
        account.withdraw(0)
    except ValueError as e:
        print(f"Error: {e}")

    try:
        account.withdraw(200)
    except InsufficientBalanceError as e:
        print(f"Error: {e}")

    try:
        account.transfer("NotAnAccount", 30)
    except TypeError as e:
        print(f"Error: {e}")

    account1 = BankAccount("Alice")
    account2 = BankAccount("Bob")

    account1.deposit(200)
    account1.transfer(account2, 50)
    assert account1.balance() == 150
    assert account2.balance() == 50
    print(f"Account 1 balance: {account1.balance()}")
    print(f"Account 2 balance: {account2.balance()}")

    assert account.balance() == 60
    print(f"Final balance: {account.balance()}")

