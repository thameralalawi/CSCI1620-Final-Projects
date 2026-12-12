# Calorie Tracker
Extract the project into a writable folder. Use Python 3.9 or later. In Thonny, install PyQt6 through Tools > Manage packages, then open main.py and press F5.

Choose a date, enter a meal and its calories, and click Add meal. Select another date to review its history. Select a meal to remove it. Entries are saved automatically in meals.db beside the program.

model.py validates entries and handles SQLite storage. tracker.ui is the editable Qt Designer view. The Tracker class in main.py connects the form to the model.

AI disclosure: ChatGPT generated this implementation, including the model, controller, and Qt Designer form.
