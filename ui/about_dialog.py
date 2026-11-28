"""Define the About dialog for the banking application."""

from PySide6.QtWidgets import QDialog, QDialogButtonBox, QLabel, QVBoxLayout


class AboutDialog(QDialog):
    """Display the application's name, version, and author."""

    def __init__(self, parent=None) -> None:
        """Initialize the About dialog."""
        super().__init__(parent)
        self.setWindowTitle("About Yarrow-Mullein Bank")
        self.setMinimumWidth(320)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h2>Yarrow-Mullein Bank</h2>"))
        layout.addWidget(QLabel("Client Services · Version 1.0.0"))
        layout.addSpacing(12)
        layout.addWidget(QLabel("Jashandeep Kaur"))
        layout.addWidget(QLabel("YOUR_COLLEGE_EMAIL"))

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok)
        buttons.accepted.connect(self.accept)
        layout.addWidget(buttons)