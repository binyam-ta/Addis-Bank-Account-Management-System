class Account:

    def __init__(self, owner, number, phone, email,
                 branch, account_type, balance=0):
        self.owner = owner
        self.account_number = number
        self.phone = phone
        self.email = email
        self.branch = branch
        self.account_type = account_type
        self.__balance = balance
        self.bank = "Commercial Bank of Ethiopia"
        self.status = "Active"

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if amount > self.__balance:
            print("Insufficient balance.")
            return

        self.__balance -= amount

    def statement(self):
        print("===== ACCOUNT =====")
        print(f"Bank: {self.bank}")
        print(f"Owner: {self.owner}")
        print(f"Account Number: {self.account_number}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")
        print(f"Branch: {self.branch}")
        print(f"Account Type: {self.account_type}")
        print(f"Status: {self.status}")
        print(f"Balance: {self.balance:.2f} ETB")
        print("-" * 40)

# ----------------------------
# Savings Account
# ----------------------------
class SavingsAccount(Account):

    def __init__(self, owner, number, phone, email,
                 branch, balance=0, rate=0.05):

        super().__init__(
            owner,
            number,
            phone,
            email,
            branch,
            "Savings",
            balance
        )

        self.rate = rate

    def add_interest(self):
        interest = self.balance * self.rate
        self.deposit(interest)

    # Override
    def statement(self):
        print("===== SAVINGS ACCOUNT =====")
        super().statement()
        print(f"Interest Rate: {self.rate * 100:.1f}%")
        print("-" * 40)

# ----------------------------
# Current Account
# ----------------------------
class CurrentAccount(Account):

    def __init__(self, owner, number, phone, email,
                 branch, balance=0, overdraft=1000):

        super().__init__(
            owner,
            number,
            phone,
            email,
            branch,
            "Current",
            balance
        )

        self.overdraft = overdraft

    # Override
    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if self.balance - amount < -self.overdraft:
            print("Overdraft limit exceeded.")
            return

        # Access the parent's private attribute
        self._Account__balance -= amount

    # Override
    def statement(self):
        print("===== CURRENT ACCOUNT =====")
        super().statement()
        print(f"Overdraft Limit: {self.overdraft:.2f} ETB")
        print("-" * 40)