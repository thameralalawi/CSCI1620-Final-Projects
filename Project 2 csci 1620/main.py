"""Launch the calorie tracker. UI and controller developed with ChatGPT assistance."""
import sys
import sqlite3
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtCore import QDate, QLocale, Qt
from PyQt6.QtWidgets import QApplication, QWidget, QListWidgetItem, QMessageBox
from model import MealLog

FOLDER = Path(__file__).resolve().parent


class Tracker(QWidget):
    """Connect the Qt Designer view to the meal log."""

    def __init__(self, log: MealLog) -> None:
        """Load the form and connect its controls."""
        super().__init__()
        uic.loadUi(str(FOLDER / "tracker.ui"), self)
        self.log = log
        self.date.setDate(QDate.currentDate())
        self.date.dateChanged.connect(self.refresh)
        self.addButton.clicked.connect(self.add)
        self.removeButton.clicked.connect(self.remove)
        self.refresh()

    def day(self) -> str:
        """Return the selected date in database format."""
        return self.date.date().toString("yyyy-MM-dd")

    def refresh(self) -> None:
        """Show meals and total calories for the selected day."""
        self.meals.clear()
        self.total.setText("Daily total unavailable")
        try:
            rows = self.log.entries(self.day())
        except sqlite3.Error as error:
            QMessageBox.warning(self, "Cannot load meals", str(error))
            return
        total = 0
        for meal_id, name, kcal in rows:
            item = QListWidgetItem(f"{name}  ·  {kcal} kcal", self.meals)
            item.setData(Qt.ItemDataRole.UserRole, meal_id)
            total += kcal
        self.total.setText(f"Daily total: {total} kcal")

    def add(self) -> None:
        """Save the form and update the list."""
        try:
            self.log.add(self.day(), self.name.text(), self.calories.text())
        except (ValueError, sqlite3.Error) as error:
            QMessageBox.warning(self, "Cannot add meal", str(error))
            return
        self.name.clear()
        self.calories.clear()
        self.refresh()
        self.name.setFocus()

    def remove(self) -> None:
        """Remove a selected meal after confirmation."""
        item = self.meals.currentItem()
        if item is None:
            QMessageBox.information(self, "Remove meal", "Select a meal first.")
            return
        if QMessageBox.question(self, "Remove meal", f"Remove {item.text()}?") != QMessageBox.StandardButton.Yes:
            return
        try:
            self.log.remove(item.data(Qt.ItemDataRole.UserRole))
        except sqlite3.Error as error:
            QMessageBox.warning(self, "Cannot remove meal", str(error))
        self.refresh()


if __name__ == "__main__":
    QLocale.setDefault(QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
    try:
        log = MealLog(FOLDER / "meals.db")
    except sqlite3.Error as error:
        QMessageBox.critical(None, "Cannot open meal log", str(error))
        sys.exit(1)
    window = Tracker(log)
    window.show()
    app.exec()
    log.db.close()
