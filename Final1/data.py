import csv
from accounts import Account, SavingAccount

FILE_NAME = "accounts.csv"


def save_accounts(accounts: list) -> None:
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        for acc in accounts:
            acc_type = "S" if type(acc).__name__ == "SavingAccount" else "A"
            writer.writerow([acc_type, acc.get_name(), acc.get_balance()])


def load_accounts() -> list:
    accounts = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                acc_type, name, balance = row
                balance = float(balance)

                acc = SavingAccount(name) if acc_type == "S" else Account(name)
                acc.set_balance(balance)

                accounts.append(acc)

    except FileNotFoundError:
        pass

    return accounts