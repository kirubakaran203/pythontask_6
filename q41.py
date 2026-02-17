from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def process(self, amount):
        pass


class PayPal(PaymentGateway):
    def process(self, amount):
        print(f"Processed {amount} via PayPal")


class Stripe(PaymentGateway):
    def process(self, amount):
        print(f"Processed {amount} via Stripe")


gateway = input("Enter gateway (paypal/stripe): ").lower()
amount = int(input("Enter amount: "))

if gateway == "paypal":
    g = PayPal()
elif gateway == "stripe":
    g = Stripe()
else:
    print("Invalid gateway")
    exit()

g.process(amount)
