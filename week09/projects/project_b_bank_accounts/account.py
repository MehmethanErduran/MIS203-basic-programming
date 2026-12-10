"""Week 9 project B (module): the BankAccount class used by main.py."""


class BankAccount:
    def __init__(self, number, owner, balance=0.0):
        self.number = number
        self.owner = owner
        self.balance = balance
        self.history = []                      # each item: (action, amount)

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self.history.append(("deposit", amount))
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.history.append(("withdraw", amount))
        return True

    def transfer(self, other, amount):
        """Move money to another BankAccount object."""
        if not self.withdraw(amount):
            return False
        other.deposit(amount)
        return True

    def __str__(self):
        return f"{self.number} {self.owner:<12} {self.balance:>10.2f} TRY"


if __name__ == "__main__":
    a = BankAccount("A1", "Test", 100)
    b = BankAccount("B1", "Other")
    assert a.transfer(b, 60) and a.balance == 40 and b.balance == 60
    assert not a.withdraw(41)
    print("account.py tests passed")
