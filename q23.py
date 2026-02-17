from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod
    def generate(self):
        pass


class SalesReport(Report):
    def generate(self):
        print("Generating Sales Report")


class UserReport(Report):
    def generate(self):
        print("Generating User Report")


r = input("Enter report type (sales/user): ").lower()

if r == "sales":
    report = SalesReport()
elif r == "user":
    report = UserReport()
else:
    print("Invalid report type")
    exit()

report.generate()
