from accounts import *

def get_bank_total(accounts: list[Account]) -> float:
    """Return the total balance of all bank accounts."""
    total = 0
    for account in accounts:
        total += account.get_balance()
    return total

def main() -> None:
    """Test the bank accounts from Lab 9."""
    a1 = Account('Thamer Alalawi')
    print(a1)
    a1.deposit(-20.50)
    a1.deposit(0)
    a1.deposit(50)
    a1.withdraw(10.5)
    print(a1)

    a2 = SavingAccount('Thamer Alalawi')
    print(a2)
    a2.deposit(-20.50)
    a2.deposit(0)
    a2.deposit(50)
    a2.withdraw(10)
    print(a2)

    a2.deposit(50)
    a2.deposit(10.5)
    a2.deposit(5)
    a2.deposit(100)
    print(a2)

    a2.withdraw(212)
    print(a2)
    a2.withdraw(211.61)
    print(a2)

    accounts = [a1, a2]

    a3 = Account('Thamer Alalawi')
    a3.deposit(135.32)
    accounts.append(a3)

    a4 = Account('Thamer Alalawi')
    a4.deposit(98.76)
    accounts.append(a4)

    a5 = SavingAccount('Thamer Alalawi')
    a5.deposit(200.00)
    accounts.append(a5)

    a6 = SavingAccount('Thamer Alalawi')
    a6.deposit(178.64)
    accounts.append(a6)

    print(f'Total at the bank is ${get_bank_total(accounts):.2f}')

# Project 1

import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from gui import BankGUI
from storage import save_accounts, load_accounts


class BankApp(BankGUI):
    """Manage bank accounts using a PyQt6 GUI."""

    def __init__(self) -> None:
        """Set up the bank application and load saved accounts."""
        super().__init__()
        self.accounts = []

        for data in load_accounts():
            if data["saving"]:
                account = SavingAccount(data["name"])
            else:
                account = Account(data["name"])

            account.set_balance(data["balance"])
            self.accounts.append(account)
            self.account_list.addItem(account.get_name())

        self.update_total()
        self.create_button.clicked.connect(self.create_account)
        self.deposit_button.clicked.connect(
            lambda: self.change_balance(True)
        )
        self.withdraw_button.clicked.connect(
            lambda: self.change_balance(False)
        )
        self.account_list.currentRowChanged.connect(
            self.update_balance
        )

    def create_account(self) -> None:
        """Create a new regular or saving account."""
        name = self.name_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Error", "Enter a name")
            return

        if self.account_type.currentIndex() == 0:
            account = Account(name)
        else:
            account = SavingAccount(name)

        self.accounts.append(account)
        self.account_list.addItem(name)
        self.account_list.setCurrentRow(len(self.accounts) - 1)
        self.name_input.clear()
        self.update_total()
        save_accounts(self.accounts)

    def change_balance(self, deposit: bool) -> None:
        """Deposit or withdraw money from the selected account."""
        index = self.account_list.currentRow()

        if index < 0:
            QMessageBox.warning(
                self, "Error", "Select an account"
            )
            return

        try:
            amount = float(self.amount_input.text())
            if not 0 < amount < 1000000000:
                raise ValueError

        except ValueError:
            QMessageBox.warning(
                self, "Error", "Enter a valid amount"
            )
            return

        account = self.accounts[index]

        success = (
            account.deposit(amount)
            if deposit
            else account.withdraw(amount)
        )

        if not success:
            QMessageBox.warning(
                self, "Error", "Transaction not allowed"
            )
            return

        self.update_balance(index)
        self.update_total()
        self.amount_input.clear()
        save_accounts(self.accounts)

    def update_balance(self, index: int) -> None:
        """Show the balance of the selected account."""
        if 0 <= index < len(self.accounts):
            balance = self.accounts[index].get_balance()
            self.balance_label.setText(
                f"Balance: ${balance:.2f}"
            )
        else:
            self.balance_label.setText("Balance: $0.00")

    def update_total(self) -> None:
        """Show the total money in all bank accounts."""
        total = get_bank_total(self.accounts)
        self.total_label.setText(
            f"Bank Total: ${total:.2f}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BankApp()
    window.show()
    sys.exit(app.exec())