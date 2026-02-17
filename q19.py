from abc import ABC, abstractmethod

class Delivery(ABC):
    @abstractmethod
    def deliver(self):
        pass


class BikeDelivery(Delivery):
    def deliver(self):
        print("Delivering by Bike")


class TruckDelivery(Delivery):
    def deliver(self):
        print("Delivering by Truck")


choice = input("Enter delivery type (bike/truck): ").lower()

if choice == "bike":
    d = BikeDelivery()
elif choice == "truck":
    d = TruckDelivery()
else:
    print("Invalid delivery type")
    exit()

d.deliver()
