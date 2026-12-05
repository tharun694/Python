
class BankAccount:

    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance=self.balance+amount
        return "Amount is Added"

    def withdraw(self,amount):
        if self.balance < amount:
             return "Insuffcient bank balance" 
        else:
            self.balance=self.balance-amount
            return "Amount is withdrawed"  

    def check_balance(self):
        return f'{self.account_holder} had amount {self.balance} rupees'


    def transfer(self,amount,user2):
         sender= user1.balance
         if sender >=amount:
             user2.balance=user2.balance+amount
             user1.balance=user1.balance-amount
             return "Amount Transfered" 
         else:
             return "Insuffcient bank balance"    


user1=BankAccount("tharun",3000)

user2=BankAccount("arun",400)
print(user1.check_balance(),user2.check_balance())
print(user1.transfer(600,user2))
print(user1.check_balance(),user2.check_balance())

        