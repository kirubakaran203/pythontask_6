from abc import ABC, abstractmethod

class Workout(ABC):
    @abstractmethod
    def calories_burned(self):
        pass


class Running(Workout):
    def calories_burned(self):
        return 400


class Cycling(Workout):
    def calories_burned(self):
        return 300


workout = input("Enter workout (running/cycling): ").lower()

if workout == "running":
    w = Running()
elif workout == "cycling":
    w = Cycling()
else:
    print("Invalid workout")
    exit()

print("Calories Burned:", w.calories_burned())
