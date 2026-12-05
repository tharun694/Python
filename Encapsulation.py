class BankAccount:
 
 def __init__(self,name,balance):
   self.__balance=balance
   self.name=name

def get_balance(self):
  return self.__balance

def deposit(self,amount):
   if amount>0:
    self.__balance=self.__balance+amount
   else:
     return "amount is added" 

def withdraw(self,amount):
  if amount>=self.__balance:
    self.__balance=self.__balance-amount    
  else:
    return "Insuffcient  bank balance" 
user1=BankAccount("tharun",3000)  
user2=BankAccount("arun",1000)  
  print(user1.__balance)


   

