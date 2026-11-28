"""Defines the ClientServicesWindow class."""

from ui.base.main_window import MainWindow


class ClientServicesWindow(MainWindow):
    """Displays client information and bank accounts."""

    def __init__(self) -> None:
        """Initialize the client services window."""
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")

        self._client_number_line_edit.textChanged.connect(
            self._reset_search_results
        )
        self._clear_action.triggered.connect(self._clear_window)
        self._exit_action.triggered.connect(self.close)

        self._clear_window()

    def _reset_search_results(self) -> None:
        """Clear the previous search results and focus the client number."""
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
