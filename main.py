class bankAccount:
    def __init__(self, balance = 0):
         self.balance = balance
 
    def deposit(self, amount):
          if amount >= 0:
            self.balance += amount
          else:
               print("You cannot deposite negative value")
           

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
            return False
        else:
             self.balance -= amount
             return True
            

    def viewBalance(self):
         print(f"You have ${self.balance} in your account")
    

    def transferBalance(self, amount, otherAccount):
         if self.withdraw(amount):
              otherAccount.deposit(amount)
              print("Transfer Successful")
         else:
              print("Transfer failed")
              


account1 = bankAccount()
account1.deposit(-10)
account1.viewBalance()

 