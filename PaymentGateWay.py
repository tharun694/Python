from abc import ABC,abstractmethod
class PaymentGateWay(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

    @abstractmethod
    def refund(self,transaction_id):
       pass  
class RazorPay(PaymentGateWay):
    def pay(self,amount):
        return f'{amount} is paid by RazorPay'
    def refund(self,transaction_id,amount):
        if transaction_id >0:
         return f'{amount} is refunded by razorpay'
        else:
         return "invalid transaction_id"

class Stripe(PaymentGateWay):
    def pay(self,amount):
        return f'{amount} is paid by Stripe'
    def refund(self,transaction_id,amount):
        if transaction_id >0:
         return f'{amount} is refunded by stripe'
        else:
           return "invalid transaction_id"

stripe=Stripe()
print(stripe.pay(3000))
print(stripe.refund(-12345, 3000))
razorpay=RazorPay()
print(razorpay.pay(3000))
print(razorpay.refund(-2, 3000))
