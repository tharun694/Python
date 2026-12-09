
from abc import ABC ,abstractmethod
class Payment(ABC):
    @abstractmethod
    def payment():
        pass


class Card(Payment):
    def __init__(self,amount):
        self.amount=amount

    def payment(self,amount):
        return f'{self.amount} is paid by creditcard'    


class UPI(Payment):
    def __init__(self,amount):
        self.amount=amount

    def payment(self,amount):
        return f'{self.amount} is paid by upi'    


upi=UPI(3000)
print(upi.payment(3000))