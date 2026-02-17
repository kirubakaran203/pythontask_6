class Config:
    def __init__(self, key):
        self.__secret_key = key

    def update_key(self, new_key):
        self.__secret_key = new_key

    def show_key(self):
        return "Access Denied"


key = input("Enter secret key: ")
c = Config(key)

new_key = input("Enter new key: ")
c.update_key(new_key)

print(c.show_key())
