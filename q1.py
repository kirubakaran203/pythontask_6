class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


initial_balance = int(input("Enter initial balance: "))
acc = BankAccount(initial_balance)

dep = int(input("Enter deposit amount: "))
acc.deposit(dep)

wd = int(input("Enter withdrawal amount: "))
acc.withdraw(wd)

print("Final Balance:", acc.get_balance())
