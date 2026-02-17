from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")


choice = input("Enter vehicle (car/bike): ").lower()

if choice == "car":
    v = Car()
elif choice == "bike":
    v = Bike()
else:
    print("Invalid choice")
    exit()

v.start()
v.stop()
