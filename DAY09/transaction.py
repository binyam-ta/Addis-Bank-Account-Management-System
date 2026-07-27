from Account import *
from Account import AccountFactory, TransferGraph
from registry import *
from structures import *

acc1 = AccountFactory.create(
    "savings",
    "Binyam",
    "CBE1001",
    "0911223344",
    "binyam@email.com",
    "Bole",
    5600
)

acc2 = AccountFactory.create(
    "current",
    "Almaz",
    "CBE1002",
    "0922334455",
    "almaz@email.com",
    "Piassa",
    3000
)

acc3 = AccountFactory.create(
    "savings",
    "Sara",
    "CBE1003",
    "0933445566",
    "sara@email.com",
    "Adama",
    6700
)

head = Branch("Head Office")
addis = Branch("Addis Region")
oromia = Branch("Oromia Region")

bole = Branch("Bole")
piassa = Branch("Piassa")
adama = Branch("Adama")

head.add_child(addis)
head.add_child(oromia)

addis.add_child(bole)
addis.add_child(piassa)

oromia.add_child(adama)

bole.add_account(acc1)
piassa.add_account(acc2)
adama.add_account(acc3)

print("===== TOTAL BANK BALANCE =====")
print(head.total_balance(), "ETB")

graph = TransferGraph()

graph.add_transfer("CBE1001", "CBE1002")
graph.add_transfer("CBE1001", "CBE1003")
graph.add_transfer("CBE1002", "CBE1004")
graph.add_transfer("CBE1003", "CBE1005")
graph.add_transfer("CBE1005", "CBE1006")

print("\n===== ACCOUNTS REACHABLE FROM CBE1001 =====")
graph.bfs("CBE1001")