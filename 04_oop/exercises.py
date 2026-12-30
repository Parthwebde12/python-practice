"""Topic 04 exercises."""


class BankAccount:
    """Simple account class using a property for read-only balance access."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount


if __name__ == "__main__":
    acct = BankAccount("Arjun", 100.0)
    acct.deposit(50.0)
    acct.withdraw(30.0)
    assert acct.balance == 120.0
    print("All Topic 04 exercise checks passed!")
