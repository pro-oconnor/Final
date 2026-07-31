from PyQt6.QtWidgets import *
from gui import *
from accounts import Account, SavingAccount
from data import load_accounts, save_accounts


class Logic(QMainWindow, Ui_MainWindow):
    """
    Controls the bank application GUI logic.
    """

    def __init__(self) -> None:
        """
        Initializes the application.
        """

        super().__init__()

        self.setupUi(self)

        self.accounts: list[Account] = load_accounts()

        self.current_name = ""
        self.current_pin = ""

        self.bt_enter.clicked.connect(self.login)
        self.btn_add.clicked.connect(self.add_account)
        self.btn_delete.clicked.connect(self.delete_account)
        self.btn_deposit.clicked.connect(self.deposit)
        self.btn_withdraw.clicked.connect(self.withdraw)

        self.type_box.setCurrentIndex(0)

        self.type_box.setCurrentIndex(0)

    def login(self) -> None:
        """
        Logs a user into their accounts using name and PIN.
        """

        name = self.name_input.text().strip()
        pin = self.pin_input.text().strip()

        if (
                name == ""
                or pin == ""
                or name == "Enter Name"
                or pin == "Enter Pin"
        ):
            QMessageBox.warning(
                self,
                "Error",
                "Name and PIN cannot be empty."
            )
            return

        existing_names = {
            account.get_name()
            for account in self.accounts
            if account.get_pin() == pin
        }

        if existing_names and name not in existing_names:
            QMessageBox.warning(
                self,
                "Error",
                "PIN already belongs to another user."
            )
            return

        self.current_name = name
        self.current_pin = pin

        self.show_accounts()

        self.windows.setCurrentIndex(1)


    def show_accounts(self) -> None:
        """
        Displays the current user's accounts.
        """

        self.list_Widget.clear()

        found = False

        for account in self.accounts:

            if (
                account.get_name() == self.current_name
                and account.get_pin() == self.current_pin
            ):

                found = True

                self.list_Widget.addItem(
                    str(account)
                )

        if not found:

            self.list_Widget.addItem(
                "No accounts created."
            )


    def get_current_accounts(self) -> list[Account]:
        """
        Gets accounts belonging to current user.

        Returns:
            User's accounts.
        """

        return [
            account
            for account in self.accounts
            if (
                account.get_name() == self.current_name
                and account.get_pin() == self.current_pin
            )
        ]


    def get_selected_type(self) -> str:
        """
        Gets selected account type.

        Returns:
            Account type.
        """

        return self.type_box.currentText()


    def add_account(self) -> None:
        """
        Creates a checking or savings account.
        """

        account_type = self.get_selected_type()

        if account_type == "":
            QMessageBox.warning(
                self,
                "Error",
                "Select account type."
            )
            return


        for account in self.get_current_accounts():

            if (
                account_type == "Checking"
                and not isinstance(account, SavingAccount)
            ):

                QMessageBox.warning(
                    self,
                    "Error",
                    "Checking account already exists."
                )
                return


            if (
                account_type == "Savings"
                and isinstance(account, SavingAccount)
            ):

                QMessageBox.warning(
                    self,
                    "Error",
                    "Savings account already exists."
                )
                return

        if account_type == "Savings":

            new_account = SavingAccount(
                self.current_name,
                self.current_pin
            )

        else:

            new_account = Account(
                self.current_name,
                self.current_pin
            )


        self.accounts.append(new_account)

        save_accounts(self.accounts)

        self.show_accounts()


    def delete_account(self) -> None:
        """
        Deletes the selected account type.
        """

        account_type = self.get_selected_type()

        for account in self.get_current_accounts():

            if (
                account_type == "Savings"
                and isinstance(account, SavingAccount)
            ):

                self.accounts.remove(account)

                save_accounts(self.accounts)

                self.show_accounts()

                return


            if (
                account_type == "Checking"
                and not isinstance(account, SavingAccount)
            ):

                self.accounts.remove(account)

                save_accounts(self.accounts)

                self.show_accounts()

                return


        QMessageBox.warning(
            self,
            "Error",
            "Account not found."
        )


    def deposit(self) -> None:
        """
        Deposits money into selected account.
        """

        try:

            amount = float(
                self.amount_input.text()
            )

            if amount <= 0:
                raise ValueError


        except ValueError:

            QMessageBox.warning(
                self,
                "Error",
                "Enter a valid amount."
            )
            return


        account = self.find_account()

        if account is None:

            QMessageBox.warning(
                self,
                "Error",
                "Account not found."
            )
            return


        account.deposit(amount)

        save_accounts(self.accounts)

        self.show_accounts()


    def withdraw(self) -> None:
        """
        Withdraws money from selected account.
        """

        try:

            amount = float(
                self.amount_input.text()
            )

            if amount <= 0:
                raise ValueError


        except ValueError:

            QMessageBox.warning(
                self,
                "Error",
                "Enter a valid amount."
            )

            return


        account = self.find_account()

        if account is None:

            QMessageBox.warning(
                self,
                "Error",
                "Account not found."
            )

            return


        if not account.withdraw(amount):

            QMessageBox.warning(
                self,
                "Error",
                "Withdrawal failed."
            )

            return


        save_accounts(self.accounts)

        self.show_accounts()


    def find_account(self) -> Account | None:
        """
        Finds selected account.

        Returns:
            Matching account or None.
        """

        account_type = self.get_selected_type()

        for account in self.get_current_accounts():

            if (
                account_type == "Savings"
                and isinstance(account, SavingAccount)
            ):

                return account


            if (
                account_type == "Checking"
                and not isinstance(account, SavingAccount)
            ):

                return account


        return None