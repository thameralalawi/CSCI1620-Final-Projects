class Account:
    """Represent a regular bank account."""

    def __init__(self, name: str, balance: float = 0) -> None:
        """Create an account with a name and balance."""
        self.__account_name = name
        self.__account_balance = 0
        self.set_balance(balance)

    def deposit(self, amount: float) -> bool:
        """Add money to the account."""
        if amount <= 0:
            return False
        self.set_balance(self.get_balance() + amount)
        return True

    def withdraw(self, amount: float) -> bool:
        """Remove money if the balance is enough."""
        if amount <= 0 or amount > self.get_balance():
            return False
        self.set_balance(self.get_balance() - amount)
        return True

    def get_balance(self) -> float:
        """Return the account balance."""
        return self.__account_balance

    def get_name(self) -> str:
        """Return the account name."""
        return self.__account_name

    def set_balance(self, value: float) -> None:
        """Set the balance without allowing negative values."""
        self.__account_balance = max(0, value)

    def set_name(self, value: str) -> None:
        """Change the account name."""
        self.__account_name = value

    def __str__(self) -> str:
        """Return the account information as text."""
        return f'Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}'


class SavingAccount(Account):
    """Represent a saving account with interest."""

    MINIMUM = 100
    RATE = 0.02

    def __init__(self, name: str) -> None:
        """Create a saving account with a minimum balance."""
        super().__init__(name, self.MINIMUM)
        self.__deposit_count = 0

    def apply_interest(self) -> None:
        """Add interest to the account balance."""
        self.set_balance(self.get_balance() * (1 + self.RATE))

    def deposit(self, amount: float) -> bool:
        """Deposit money and apply interest every five deposits."""
        if not super().deposit(amount):
            return False
        self.__deposit_count += 1
        if self.__deposit_count % 5 == 0:
            self.apply_interest()
        return True

    def withdraw(self, amount: float) -> bool:
        """Withdraw money while keeping the minimum balance."""
        if self.get_balance() - amount < self.MINIMUM:
            return False
        return super().withdraw(amount)

    def set_balance(self, value: float) -> None:
        """Keep the saving balance at least 100."""
        super().set_balance(max(self.MINIMUM, value))

    def __str__(self) -> str:
        """Return saving account information as text."""
        return f'SAVING ACCOUNT: {super().__str__()}'
