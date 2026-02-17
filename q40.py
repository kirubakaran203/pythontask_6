import random
from datetime import datetime

data = list(map(int, input("Enter dataset: ").split()))
split_ratio = float(input("Enter split ratio (0-1): "))

random.shuffle(data)
split_point = int(len(data) * split_ratio)

train = data[:split_point]
test = data[split_point:]

print("Train Data:", train)
print("Test Data:", test)
print("Split Time:", datetime.now())
