"""Defines the ClientServicesWindow class."""

from decimal import Decimal

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTableWidgetItem

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from account.client import Client
from ui.about_dialog import AboutDialog
from ui.base.main_window import MainWindow
from ui.client_transaction_dialog import ClientTransactionDialog


class ClientServicesWindow(MainWindow):
    """Display client information and bank accounts."""

    def __init__(self) -> None:
        """Initialize the client services window."""
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
        self.__clients = self.__load_client_data()
        self.__accounts_by_number: dict[str, BankAccount] = {}

        self._client_number_line_edit.textChanged.connect(
            self._reset_search_results
        )
        self._search_button.clicked.connect(self._search_for_client)
        self._account_table.cellDoubleClicked.connect(self._open_transaction)
        self._clear_action.triggered.connect(self._clear_window)
        self._exit_action.triggered.connect(self.close)
        self._about_action.triggered.connect(self._show_about)

        self._clear_window()

    def __load_client_data(self) -> list:
        """Return sample clients and their accounts."""
        return [
            ["1010", "Pete", "Zahut", "pete@example.com", [
                ["11111111", "1010", "1000.00", "1"],
            ]],
            ["2020", "Maya", "Singh", "maya@example.com", [
                ["22222221", "2020", "2450.75", "1"],
                ["22222222", "2020", "150.00", "0"],
            ]],
            ["3030", "Nina", "Patel", "nina@example.com", [
                ["33333331", "3030", "825.50", "1"],
                ["33333332", "3030", "200.00", "2"],
            ]],
            ["4040", "Alex", "Martin", "alex@example.com", [
                ["44444441", "4040", "3120.00", "1"],
                ["44444442", "4040", "0.00", "3"],
            ]],
        ]

    def _reset_search_results(self) -> None:
        """Clear search results and focus the client number field."""
        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.hide()
        self._account_table.setRowCount(0)
        self._search_button.setEnabled(True)
        self._client_number_line_edit.setFocus()

    def _clear_window(self) -> None:
        """Reset the window to its initial state."""
        if self._client_number_line_edit.text():
            self._client_number_line_edit.clear()
        else:
            self._reset_search_results()

    def _search_for_client(self) -> None:
        """Display the matching client and their accounts."""
        client_number_input = self._client_number_line_edit
        client_number_input.setFocus()
        client_number_input.selectAll()
        client_number = client_number_input.text().strip()

        for number, first_name, last_name, email, accounts in self.__clients:
            if number == client_number:
                owner = Client(int(number), f"{first_name} {last_name}", email)
                self._search_button.setEnabled(False)
                self._name_label.setText(owner.name)
                self._email_label.setText(owner.email_address)
                self._display_accounts(accounts, owner)
                return

        self._search_error_label.setText("Client not found")
        self._search_error_label.show()

    def _display_accounts(self, accounts: list, owner: Client) -> None:
        """Populate the table with account numbers, balances, and statuses."""
        self._account_table.setRowCount(len(accounts))

        for row, (account_number, _, balance, status) in enumerate(accounts):
            if account_number not in self.__accounts_by_number:
                self.__accounts_by_number[account_number] = BankAccount(
                    int(account_number),
                    Decimal(balance),
                    owner,
                    AccountStatus(int(status)),
                )

            account = self.__accounts_by_number[account_number]
            account_item = QTableWidgetItem(account_number)
            balance_item = QTableWidgetItem(f"${account.balance:,.2f}")
            status_item = QTableWidgetItem(account.status.name)

            account_item.setTextAlignment(
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
            )
            balance_item.setTextAlignment(
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
            )
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            self._account_table.setItem(row, 0, account_item)
            self._account_table.setItem(row, 1, balance_item)
            self._account_table.setItem(row, 2, status_item)

    def _open_transaction(self, row: int, _column: int) -> None:
        """Open the transaction dialog for an active account."""
        account_number = self._account_table.item(row, 0).text()
        account = self.__accounts_by_number[account_number]

        if account.status != AccountStatus.ACTIVE:
            return

        dialog = ClientTransactionDialog(account)
        if dialog.exec() == 0:
            self._account_table.item(row, 1).setText(f"${account.balance:,.2f}")

    def _show_about(self) -> None:
        """Open the application's About dialog."""
        AboutDialog(self).exec()