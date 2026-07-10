class Account:
  
   def __init__(self, owner,number, balance=0):
     self.owner = owner
     self.account_number = number
     self.__balance = balance
   @property
   def balance(self):
       return self.__balance
   def deposit(self, amount):
      if amount <= 0:
          print("Deposit amount must be positive.")
          return
      self.__balance += amount
   def withdraw(self, amount):
     self.__balance -= amount
   def statement(self):
       print(f"{self.owner}: {self.balance} ETB")

acc = Account("Almaz", "CBE-1001", 1500)
acc.deposit(500)
print(acc.balance)  # Output: 2000
