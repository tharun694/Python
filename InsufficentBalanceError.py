
class InsufficentBalanceError(Exception):
    
    def check(amount,balance):
        if amount>balance:
         raise InsufficentBalanceError("Insufficient balance")
        else:
           return balance-amount