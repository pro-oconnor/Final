import sys
from PyQt6.QtWidgets import QApplication
from gui import BankGUI
from logic import BankLogic
from data import load_accounts


def main() -> None:
    app = QApplication(sys.argv)

    accounts = load_accounts()
    logic = BankLogic(accounts)

    window = BankGUI(logic)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()