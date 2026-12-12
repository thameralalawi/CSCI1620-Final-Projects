from pathlib import Path
from PyQt6.QtWidgets import QWidget
from PyQt6 import uic


class BankGUI(QWidget):
    """Load the bank GUI created with Qt Designer."""

    def __init__(self) -> None:
        """Set up the bank window."""
        super().__init__()
        uic.loadUi(str(Path(__file__).with_name("bank.ui")), self)
