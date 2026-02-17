from abc import ABC, abstractmethod

class Character(ABC):
    @abstractmethod
    def attack(self):
        pass


class Warrior(Character):
    def attack(self):
        print("Warrior attacks with sword")


class Mage(Character):
    def attack(self):
        print("Mage attacks with magic")


choice = input("Choose character (warrior/mage): ").lower()

if choice == "warrior":
    c = Warrior()
elif choice == "mage":
    c = Mage()
else:
    print("Invalid choice")
    exit()

c.attack()
