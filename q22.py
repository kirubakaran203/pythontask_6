from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTime(Employee):
    def calculate_salary(self):
        return 30000


class Contract(Employee):
    def calculate_salary(self):
        return 15000


emp_type = input("Enter employee type (full/contract): ").lower()
name = input("Enter employee name: ")

if emp_type == "full":
    e = FullTime(name)
elif emp_type == "contract":
    e = Contract(name)
else:
    print("Invalid employee type")
    exit()

print("Salary:", e.calculate_salary())
