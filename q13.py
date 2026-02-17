from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with key")


class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started with self-start")


choice = input("Enter vehicle type (car/bike): ").lower()

if choice == "car":
    v = Car()
elif choice == "bike":
    v = Bike()
else:
    print("Invalid vehicle")
    exit()

v.start_engine()
