from Account import Account, SavingsAccount, CurrentAccount


acc1 = Account(
    "Almaz",
    "CBE-1001",
    "0911223344",
    "almaz@email.com",
    "Addis Ababa",
    "Standard",
    2500
)

acc2 = SavingsAccount(
    "Binyam",
    "CBE-1002",
    "0922334455",
    "binyam@email.com",
    "Debre Berhan",
    5000,
    rate=0.08
)

acc3 = CurrentAccount(
    "Sara",
    "CBE-1003",
    "0933445566",
    "sara@email.com",
    "Adama",
    1000,
    overdraft=2000
)


# Transactions
acc1.deposit(500)

acc2.add_interest()

acc3.withdraw(2500)    # Balance becomes -1500
acc3.deposit(300)


# Polymorphism
accounts = [acc1, acc2, acc3]

for account in accounts:
    account.statement()