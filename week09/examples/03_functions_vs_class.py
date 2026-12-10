"""Week 9 example 3: why classes? The same bank account, first with variables, then with a class."""

# Without a class: every account needs its own variables, and nothing keeps them together.
owner_1 = "Ali"
balance_1 = 1000
owner_2 = "Ayse"
balance_2 = 500


def deposit(balance, amount):
    return balance + amount


balance_1 = deposit(balance_1, 200)
print(owner_1, balance_1)


# With a class: the data (owner, balance) and the actions (deposit, withdraw) live together.
class BankAccount:
    def __init__(self, owner, balance=0.0):     # balance has a default value
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount


ali = BankAccount("Ali", 1000)
ayse = BankAccount("Ayse", 500)
empty = BankAccount("Can")                     # uses the default balance 0.0

ali.deposit(200)
ayse.withdraw(800)                             # Insufficient balance.
ayse.withdraw(100)

for account in (ali, ayse, empty):
    print(f"{account.owner}: {account.balance:.2f} TRY")
