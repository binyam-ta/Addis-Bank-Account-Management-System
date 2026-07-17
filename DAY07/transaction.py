from Account import AccountFactory, AuditLog, SMSAlert
from registry import AccountRegistry

# -----------------------
# Create registry
# -----------------------

registry = AccountRegistry()

# -----------------------
# Create observers
# -----------------------

sms = SMSAlert()
audit = AuditLog()

# -----------------------
# Create accounts using Factory
# -----------------------

acc1 = AccountFactory.create(
    kind="savings",
    owner="Binyam",
    number="CBE1001",
    phone="0911223344",
    email="binyam@email.com",
    branch="Addis Ababa",
    balance=5000
)

acc2 = AccountFactory.create(
    kind="current",
    owner="Bubfsayam",
    number="CBE1006",
    phone="0911223344",
    email="bopijdm@email.com",
    branch="Addis Ababa",
    balance=3000
)

# -----------------------
# Subscribe observers
# -----------------------

acc1.subscribe(sms)
acc1.subscribe(audit)

acc2.subscribe(sms)
acc2.subscribe(audit)

# -----------------------
# Add accounts to registry
# -----------------------

registry.add(acc1)
registry.add(acc2)

# -----------------------
# Transactions
# -----------------------

acc1.deposit(500)
acc1.withdraw(200)
acc1.deposit(300)

print(f"Balance before undo: {acc1.balance}")

acc1.undo_last()

print(f"Balance after undo: {acc1.balance}")

# -----------------------
# O(1) Lookup
# -----------------------

print("\nFinding account...\n")

account = registry.find("CBE1001")

if account:
    account.statement()

# -----------------------
# List all accounts
# -----------------------

print("\nAll Accounts\n")

for account in registry.list_all():
    account.statement()