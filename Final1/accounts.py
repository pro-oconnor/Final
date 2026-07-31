class Account:
    """
    Represents a bank account.

    Stores account name, PIN, and account balance.
    """

    def __init__(self, name: str, pin: str, balance: float = 0.0) -> None:
        """
        Initializes an account.

        Args:
            name: Account owner's name.
            pin: Account owner's PIN.
            balance: Starting account balance.
        """
        self.__account_name = name
        self.__account_pin = pin
        self.__account_balance = 0.0
        self.set_balance(balance)

    def deposit(self, amount: float) -> bool:
        """
        Deposits money into the account.

        Args:
            amount: Amount to deposit.

        Returns:
            True if successful, False otherwise.
        """
        if amount <= 0:
            return False

        self.__account_balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        """
        Withdraws money from the account.

        Args:
            amount: Amount to withdraw.

        Returns:
            True if successful, False otherwise.
        """
        if amount <= 0 or amount > self.__account_balance:
            return False

        self.__account_balance -= amount
        return True

    def get_balance(self) -> float:
        """
        Gets current balance.

        Returns:
            Account balance.
        """
        return self.__account_balance

    def get_name(self) -> str:
        """
        Gets account owner's name.

        Returns:
            Account name.
        """
        return self.__account_name

    def get_pin(self) -> str:
        """
        Gets account PIN.

        Returns:
            Account PIN.
        """
        return self.__account_pin

    def set_balance(self, value: float) -> None:
        """
        Sets account balance.

        Args:
            value: New balance.
        """
        if value < 0:
            self.__account_balance = 0.0
        else:
            self.__account_balance = value

    def set_name(self, value: str) -> None:
        """
        Changes account name.

        Args:
            value: New account name.
        """
        self.__account_name = value

    def set_pin(self, value: str) -> None:
        """
        Changes account PIN.

        Args:
            value: New PIN.
        """
        self.__account_pin = value

    def __str__(self) -> str:
        """
        Returns account information.

        Returns:
            Formatted account information.
        """
        return (
            f"CHECKING {self.get_name()} = "
            f"{self.get_balance():.2f}"
        )


class SavingAccount(Account):
    """
    Represents a savings account.
    """

    MINIMUM = 100
    RATE = 0.02

    def __init__(
        self,
        name: str,
        pin: str,
        balance: float = MINIMUM
    ) -> None:
        """
        Initializes a savings account.

        Args:
            name: Account owner's name.
            pin: Account PIN.
            balance: Starting balance.
        """
        super().__init__(name, pin, balance)
        self.__deposit_count = 0

    def apply_interest(self) -> None:
        """
        Applies interest to savings account.
        """
        interest = self.get_balance() * SavingAccount.RATE
        self.set_balance(self.get_balance() + interest)

    def deposit(self, amount: float) -> bool:
        """
        Deposits money and applies interest every five deposits.

        Args:
            amount: Amount to deposit.

        Returns:
            True if successful, False otherwise.
        """
        if amount <= 0:
            return False

        super().deposit(amount)
        self.__deposit_count += 1

        if self.__deposit_count % 5 == 0:
            self.apply_interest()

        return True

    def withdraw(self, amount: float) -> bool:
        """
        Withdraws money while maintaining minimum balance.

        Args:
            amount: Amount to withdraw.

        Returns:
            True if successful, False otherwise.
        """
        if amount <= 0:
            return False

        if self.get_balance() - amount < SavingAccount.MINIMUM:
            return False

        return super().withdraw(amount)

    def set_balance(self, value: float) -> None:
        """
        Sets savings balance while enforcing minimum.

        Args:
            value: New balance.
        """
        if value < SavingAccount.MINIMUM:
            super().set_balance(SavingAccount.MINIMUM)
        else:
            super().set_balance(value)

    def __str__(self) -> str:
        """
        Returns savings account information.

        Returns:
            Formatted savings information.
        """
        return (
            f"SAVINGS {self.get_name()} = "
            f"{self.get_balance():.2f}"
        )