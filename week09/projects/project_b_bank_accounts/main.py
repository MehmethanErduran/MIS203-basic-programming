"""Week 9 project B: a bank desk that works with BankAccount objects from account.py.

Run from this folder:  python3 main.py
"""
import account                                   # second import style: module.ClassName

accounts = {
    "1001": account.BankAccount("1001", "Ali", 1500),
    "1002": account.BankAccount("1002", "Ayse", 800),
}


def read_amount():
    try:
        return float(input("Amount: "))
    except ValueError:
        print("Enter a number.")
        return 0.0


def get_account(prompt="Account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        print("Unknown account.")
    return acc


def main():
    while True:
        command = input("\n[list / open / deposit / withdraw / transfer / history / quit]: ").strip().lower()
        if command == "list":
            for acc in accounts.values():
                print(acc)
        elif command == "open":
            number = input("New account number: ").strip()
            owner = input("Owner: ").strip()
            if not number or number in accounts or not owner:
                print("Number must be new and owner cannot be empty.")
            else:
                accounts[number] = account.BankAccount(number, owner)
                print("Account opened.")
        elif command in ("deposit", "withdraw"):
            acc = get_account()
            if acc:
                action = acc.deposit if command == "deposit" else acc.withdraw   # a method is also a value
                print("Done." if action(read_amount()) else "Not possible.")
        elif command == "transfer":
            source = get_account("From: ")
            target = get_account("To: ") if source else None
            if source and target:
                print("Done." if source.transfer(target, read_amount()) else "Not possible.")
        elif command == "history":
            acc = get_account()
            if acc:
                for action, amount in acc.history:
                    print(f"{action:<8} {amount:>10.2f}")
        elif command == "quit":
            break
        else:
            print("Unknown command.")


main()
