class Account:
    """Represents a basic bank account."""

    def __init__(self, name: str, balance: float = 0) -> None:
        self.__account_name = name
        self.__account_balance = 0.0
        self.set_balance(balance)

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self.__account_balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self.__account_balance:
            return False
        self.__account_balance -= amount
        return True

    def get_balance(self) -> float:
        return self.__account_balance

    def get_name(self) -> str:
        return self.__account_name

    def set_balance(self, value: float) -> None:
        self.__account_balance = max(0, value)


class SavingAccount(Account):
    """Savings account with minimum balance and interest."""

    MINIMUM: float = 100
    RATE: float = 0.02

    def __init__(self, name: str) -> None:
        super().__init__(name, SavingAccount.MINIMUM)
        self.__deposit_count = 0

    def apply_interest(self) -> None:
        interest = self.get_balance() * SavingAccount.RATE
        self.set_balance(self.get_balance() + interest)

    def deposit(self, amount: float) -> bool:
        if not super().deposit(amount):
            return False

        self.__deposit_count += 1
        if self.__deposit_count % 5 == 0:
            self.apply_interest()

        return True

    def withdraw(self, amount: float) -> bool:
        if self.get_balance() - amount < SavingAccount.MINIMUM:
            return False
        return super().withdraw(amount)