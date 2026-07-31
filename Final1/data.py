import csv

from accounts import Account, SavingAccount


FILE_NAME = "accounts.csv"


def save_accounts(accounts: list[Account]) -> None:
    """
    Saves all accounts into the CSV file.

    Args:
        accounts: List of Account objects to save.
    """

    try:
        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            for account in accounts:

                if isinstance(account, SavingAccount):
                    account_type = "S"
                else:
                    account_type = "C"

                writer.writerow(
                    [
                        account_type,
                        account.get_name(),
                        account.get_pin(),
                        account.get_balance()
                    ]
                )

    except Exception as error:
        print(f"Error saving accounts: {error}")


def load_accounts() -> list[Account]:
    """
    Loads accounts from the CSV file.

    Returns:
        List of Account objects.
    """

    accounts = []

    try:
        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.reader(file)

            for row in reader:

                if len(row) != 4:
                    continue

                account_type, name, pin, balance = row

                balance = float(balance)

                if account_type == "S":

                    account = SavingAccount(
                        name,
                        pin,
                        balance
                    )

                else:

                    account = Account(
                        name,
                        pin,
                        balance
                    )

                accounts.append(account)

    except FileNotFoundError:
        pass

    except ValueError:
        print("Invalid balance value in CSV.")

    except Exception as error:
        print(f"Error loading accounts: {error}")

    return accounts