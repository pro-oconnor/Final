from PyQt6.QtWidgets import *
from logic import BankLogic
from data import save_accounts


class BankGUI(QWidget):
    def __init__(self, logic: BankLogic):
        super().__init__()

        self.logic = logic
        self.setWindowTitle("Bank System")
        self.setFixedSize(420, 360)

        layout = QVBoxLayout()

        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter name")

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Enter amount")

        self.type_box = QComboBox()
        self.type_box.addItems(["Checking", "Savings"])

        layout.addWidget(self.name_input)
        layout.addWidget(self.type_box)
        layout.addWidget(self.amount_input)

        btn_add = QPushButton("Add Account")
        btn_delete = QPushButton("Delete Account")
        btn_deposit = QPushButton("Deposit")
        btn_withdraw = QPushButton("Withdraw")


        layout.addWidget(btn_add)
        layout.addWidget(btn_delete)
        layout.addWidget(btn_deposit)
        layout.addWidget(btn_withdraw)


        self.setLayout(layout)

        btn_add.clicked.connect(self.add_account)
        btn_delete.clicked.connect(self.delete_account)
        btn_deposit.clicked.connect(self.deposit)
        btn_withdraw.clicked.connect(self.withdraw)


        self.refresh()

    def clear_inputs(self):
        self.name_input.clear()
        self.amount_input.clear()

    def get_selected_account(self):
        """Use typed name + dropdown selection."""
        name = self.name_input.text().strip()
        acc_type = self.type_box.currentText()

        if not name:
            return None, None

        return name, acc_type

    def refresh(self):
        self.list_widget.clear()
        for acc in self.logic.get_accounts():
            acc_type = "Savings" if type(acc).__name__ == "SavingAccount" else "Checking"
            self.list_widget.addItem(
                f"{acc.get_name()} ({acc_type}) - ${acc.get_balance():.2f}"
            )

    def add_account(self):
        try:
            name = self.name_input.text().strip()
            amount = float(self.amount_input.text())

            if not name:
                raise ValueError

            self.logic.create_account(name, self.type_box.currentText(), amount)

            self.refresh()
            self.clear_inputs()

        except Exception:
            QMessageBox.warning(self, "Error", "Invalid input")

    def withdraw(self):
        try:
            name, acc_type = self.get_selected_account()
            amount = float(self.amount_input.text())

            if not name:
                raise ValueError("Enter a name")

            if not self.logic.withdraw(name, acc_type, amount):
                if acc_type == "Savings":
                    raise ValueError("Cannot go below $100")
                else:
                    raise ValueError("Invalid withdrawal")

            self.refresh()
            self.clear_inputs()

        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def deposit(self):
        try:
            name, acc_type = self.get_selected_account()
            amount = float(self.amount_input.text())

            if not name:
                raise ValueError("Enter a name")

            if not self.logic.deposit(name, acc_type, amount):
                raise ValueError("Account not found or invalid deposit")

            self.refresh()
            self.clear_inputs()

        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def delete_account(self):
        try:
            name, acc_type = self.get_selected_account()

            if not name:
                raise ValueError("Enter a name")

            confirm = QMessageBox.question(
                self,
                "Confirm Delete",
                f"Delete {name} ({acc_type})?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

            if confirm == QMessageBox.StandardButton.Yes:
                if not self.logic.delete_account(name, acc_type):
                    raise ValueError("Account not found")

                self.refresh()
                self.clear_inputs()

        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def closeEvent(self, event):
        save_accounts(self.logic.get_accounts())
        event.accept()