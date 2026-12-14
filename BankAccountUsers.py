
from InsufficentBalanceError import InsufficentBalanceError
class BankAccountUsers:
    insufficent=InsufficentBalanceError
    def __init__(self,balance):
        self.balance=balance

    
    def withdraw(self,amount):
        try:
            if amount<0  or type(amount)!=int:
                raise Exception("Error")
            self.balance= self.insufficent.check(amount,self.balance)
        except Exception as e:
            return "Transaction Failed"
        else:
            return "Transaction success"
        finally:
            print("Transaction completed balance amount is",self.balance)

user1=BankAccountUsers(3000)
print(user1.withdraw(1000))

        