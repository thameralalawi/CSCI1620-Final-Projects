from pathlib import Path
import csv
from accounts import Account, SavingAccount


def save_accounts(accounts: list[Account]) -> None:
    """Save bank accounts to a CSV file."""
    with open(Path(__file__).with_name("accounts.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "balance", "saving"])

        for account in accounts:
            writer.writerow([
                account.get_name(),
                account.get_balance(),
                isinstance(account, SavingAccount)
            ])


def load_accounts() -> list[dict]:
    """Load bank accounts from a CSV file."""
    accounts = []

    try:
        with open(Path(__file__).with_name("accounts.csv"), "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                accounts.append({
                    "name": row["name"],
                    "balance": float(row["balance"]),
                    "saving": row["saving"] == "True"
                })

    except FileNotFoundError:
        pass

    return accounts
