class BankAccount:
    """A simple bank account with transaction history and operator support."""

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self._history = []

        # Set the initial balance before applying the requested account status.
        self.is_active = True
        self.balance = balance
        self.is_active = is_active

    @property
    def balance(self):
        """Return the current account balance."""
        return self._balance

    @balance.setter
    def balance(self, value):
        """Validate and update the account balance."""
        if not self.is_active:
            raise ValueError("Account is inactive.")

        if value < 0:
            raise ValueError("Balance cannot be negative.")

        self._balance = value

    def deposit(self, amount):
        """Deposit a positive amount and record the successful transaction."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        # The balance setter also checks whether the account is active.
        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        """Withdraw a positive amount if the account has enough money."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("Insufficient funds.")

        # The balance setter also checks whether the account is active.
        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        """Return a copy to prevent external modification of the history."""
        return self._history.copy()

    def __len__(self):
        """Return the number of successful transactions."""
        return len(self._history)

    def __getitem__(self, index):
        """Return a transaction by its index."""
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        """Return a string that can be used to recreate the account."""
        if self.is_active:
            return f"BankAccount({self.owner!r}, {self.balance!r})"

        return (
            f"BankAccount({self.owner!r}, {self.balance!r}, "
            f"is_active=False)"
        )

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance
        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        # Reuse deposit to keep validation and history recording consistent.
        self.deposit(amount)
        return self

    def close_account(self):
        """Deactivate the account."""
        self.is_active = False

    def __float__(self):
        """Return the account balance as a float."""
        return float(self.balance)

    def __bool__(self):
        """An account is truthy only when it is active and has a balance."""
        return self.is_active and self.balance != 0


def main():
    print("=== 1. Create an Account and Display Its Information ===")
    account = BankAccount("Ali", 5000)
    print(account)
    print("Representation:", repr(account))

    print("\n=== 2. Deposit, Withdrawal, and Transaction History ===")
    account.deposit(2000)
    account.withdraw(1000)
    print("Transaction history:", account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    print("\n=== 3. Validate a Negative Balance ===")
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    print("\n=== 4. Create a Second Account ===")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\n=== 5. Compare the Accounts ===")
    print("Are the balances equal?", account == acc2)
    print("Is the first balance greater than the second?", account > acc2)

    print("\n=== 6. Add Two Accounts ===")
    acc3 = account + acc2
    print("Combined account:", acc3)
    print("Combined account representation:", repr(acc3))

    print("\n=== Additional Test: In-Place Addition (+=) ===")
    account += 1000
    print("Balance after adding 1000:", account.balance)
    print("Updated transaction history:", account.history)

    print("\n=== 7. Deactivate the Account ===")
    account.close_account()
    print("Is the account active?", account.is_active)

    try:
        account.deposit(500)
    except ValueError as error:
        print("Error when depositing into an inactive account:", error)

    try:
        account.balance = 7000
    except ValueError as error:
        print("Error when changing the balance of an inactive account:", error)

    print("\n=== 8. Type Conversion and Boolean Evaluation ===")
    print("Balance as a float:", float(account))

    if account:
        print("The account is active and has a positive balance.")
    else:
        print("The account is inactive or has no balance.")

    print("\n=== Additional Test: An Active Account with Zero Balance ===")
    empty_account = BankAccount("Sara", 0)

    if empty_account:
        print("The account is active and has a balance.")
    else:
        print("The account is active, but its balance is zero.")

    print("\n=== All Tests Completed ===")


if __name__ == "__main__":
    main()
