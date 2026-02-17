import random
from datetime import datetime

data = list(map(int, input("Enter training data: ").split()))

random.shuffle(data)
time = datetime.now()

print("Shuffled Data:", data)
print("Training Time:", time)
