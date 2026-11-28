from decimal import Decimal, DecimalException

from PySide6.QtWidgets import QMessageBox

from account.bank_account import BankAccount
from ui.base.transaction_dialog import TransactionDialog


class ClientTransactionDialog(TransactionDialog):
    """Process a deposit or withdrawal for a bank account."""

    def __init__(self, account: BankAccount) -> None:
        """Initialize the dialog with the selected account."""
        super().__init__()
        self.__account = account

        self.setWindowTitle("Yarrow-Mullein Bank :: Account Transaction")
        self._account_number_label.setText(str(account.account_id))
        self._current_balance_label.setText(f"${account.balance:,.2f}")
        self._transaction_type_combobox.setCurrentIndex(-1)
        self._amount_line_edit.clear()
        self._transaction_error_label.clear()
        self._transaction_type_combobox.setFocus()

        self._process_transaction_button.clicked.connect(
            self._process_transaction
        )

    def _process_transaction(self) -> None:
        """Validate, confirm, and process the transaction."""
        transaction_type = self._transaction_type_combobox.currentText()
        if not transaction_type:
            self._transaction_error_label.setText(
                "Please choose a transaction type."
            )
            return

        try:
            amount = Decimal(self._amount_line_edit.text().strip())
        except DecimalException:
            self._transaction_error_label.setText("Please enter a valid amount.")
            return

        if not amount.is_finite() or amount < 0:
            self._transaction_error_label.setText("Please enter a valid amount.")
            return

        self._transaction_error_label.clear()

        buttons = QMessageBox.StandardButton
        choice = QMessageBox.question(
            self,
            "Process Transaction",
            f"{transaction_type} ${amount:,.2f}\nComplete this transaction?",
            buttons.Yes | buttons.No | buttons.Cancel,
            buttons.Cancel,
        )

        if choice == buttons.No:
            self.done(0)
            return

        if choice != buttons.Yes:
            return

        try:
            if transaction_type == "Deposit":
                self.__account.deposit(amount)
            else:
                self.__account.withdraw(amount)
        except (ValueError, DecimalException):
            QMessageBox.critical(
                self,
                "Transaction Error!",
                "An error occurred while processing the transaction.",
            )
            self.done(1)
            return

        self.done(0)
