from abc import ABC, abstractmethod

class Evaluation(ABC):
    @abstractmethod
    def calculate(self, marks):
        pass


class Percentage(Evaluation):
    def calculate(self, marks):
        return sum(marks) / len(marks)


class Grade(Evaluation):
    def calculate(self, marks):
        avg = sum(marks) / len(marks)
        return "A" if avg >= 75 else "B"


marks = list(map(int, input("Enter marks: ").split()))
mode = input("Enter evaluation mode (percentage/grade): ").lower()

if mode == "percentage":
    e = Percentage()
elif mode == "grade":
    e = Grade()
else:
    print("Invalid evaluation mode")
    exit()

print("Result:", e.calculate(marks))
