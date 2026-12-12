"""Meal storage. Developed with ChatGPT assistance for CSCI 1620."""
import sqlite3
from pathlib import Path


class MealLog:
    """Store meals by date in a local SQLite database."""

    def __init__(self, path: Path) -> None:
        """Open the database and prepare the meals table."""
        self.db = sqlite3.connect(path)
        with self.db:
            self.db.execute("""CREATE TABLE IF NOT EXISTS meals (
                id INTEGER PRIMARY KEY, day TEXT NOT NULL,
                name TEXT NOT NULL, kcal INTEGER NOT NULL CHECK(kcal >= 0))""")

    def add(self, day: str, name: str, calories: str) -> None:
        """Validate and save one meal."""
        name = name.strip()
        calories = calories.strip()
        if not name:
            raise ValueError("Enter a meal name.")
        if not calories.isascii() or not calories.isdecimal() or len(calories) > 6:
            raise ValueError("Enter calories as a whole number from 0 to 999999.")
        with self.db:
            self.db.execute("INSERT INTO meals(day,name,kcal) VALUES(?,?,?)",
                            (day, name, int(calories)))

    def entries(self, day: str) -> list[tuple[int, str, int]]:
        """Return meal IDs, names and calories for the selected day."""
        return self.db.execute("SELECT id,name,kcal FROM meals WHERE day=? ORDER BY id",
                               (day,)).fetchall()

    def remove(self, meal_id: int) -> None:
        """Delete exactly the selected entry, even when names repeat."""
        with self.db:
            self.db.execute("DELETE FROM meals WHERE id=?", (meal_id,))
