from accounts import Account, SavingAccount


class BankLogic:
    """Business logic layer."""

    def __init__(self, accounts: list) -> None:
        self.accounts = accounts

    def create_account(self, name: str, acc_type: str, balance: float) -> None:
        if self.find_account(name, acc_type):
            raise ValueError("That account type already exists for this user")

        if acc_type == "Savings":
            acc = SavingAccount(name)
            acc.set_balance(balance)
        else:
            acc = Account(name, balance)

        self.accounts.append(acc)

    def find_account(self, name: str, acc_type: str = None):
        for acc in self.accounts:
            if acc.get_name().lower() == name.lower():

                if acc_type is None:
                    return acc

                if acc_type == "Savings" and type(acc).__name__ == "SavingAccount":
                    return acc

                if acc_type == "Checking" and type(acc).__name__ == "Account":
                    return acc

        return None

    def deposit(self, name: str, acc_type: str, amount: float) -> bool:
        acc = self.find_account(name, acc_type)
        if acc:
            return acc.deposit(amount)
        return False

    def withdraw(self, name: str, acc_type: str, amount: float) -> bool:
        acc = self.find_account(name, acc_type)
        if acc:
            return acc.withdraw(amount)
        return False

    def delete_account(self, name: str, acc_type: str) -> bool:
        acc = self.find_account(name, acc_type)
        if acc:
            self.accounts.remove(acc)
            return True
        return False

    def get_accounts(self):
        return self.accounts