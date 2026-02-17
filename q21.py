class Book:
    def __init__(self, title, price):
        self.title = title
        self.__price = price

    def update_price(self, new_price):
        if new_price > 0:
            self.__price = new_price

    def get_price(self):
        return self.__price


title = input("Enter book title: ")
price = int(input("Enter book price: "))

b = Book(title, price)

new_price = int(input("Enter new price: "))
b.update_price(new_price)

print("Updated Price:", b.get_price())
