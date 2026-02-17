class Employee:
    def __init__(self, salary):
        self.__salary = salary   

    def update_salary(self, amount):
        if amount > 0:
            self.__salary += amount
        else:
            print("Invalid amount")

    def get_salary(self):
        return self.__salary


salary = int(input("Enter initial salary: "))
emp = Employee(salary)

inc = int(input("Enter increment amount: "))
emp.update_salary(inc)

print("Updated Salary:", emp.get_salary())
