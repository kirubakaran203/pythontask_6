from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Card")


class UPIPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using UPI")


method = input("Enter payment method (card/upi): ").lower()
amount = int(input("Enter amount: "))

if method == "card":
    payment = CardPayment()
elif method == "upi":
    payment = UPIPayment()
else:
    print("Invalid payment method")
    exit()

payment.pay(amount)
