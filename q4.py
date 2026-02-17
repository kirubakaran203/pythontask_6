class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def study(self):
        print(self.name, "is studying")


class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


role = input("Enter role (student/teacher): ").lower()
name = input("Enter name: ")
age = int(input("Enter age: "))

if role == "student":
    p = Student(name, age)
    p.study()
elif role == "teacher":
    p = Teacher(name, age)
    p.teach()
else:
    print("Invalid role")
