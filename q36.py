from abc import ABC, abstractmethod

class Enemy(ABC):
    @abstractmethod
    def act(self):
        pass


class Zombie(Enemy):
    def act(self):
        print("Zombie attacks!")


class Alien(Enemy):
    def act(self):
        print("Alien shoots laser!")


enemy_type = input("Enter enemy type (zombie/alien): ").lower()

if enemy_type == "zombie":
    e = Zombie()
elif enemy_type == "alien":
    e = Alien()
else:
    print("Invalid enemy")
    exit()

e.act()
