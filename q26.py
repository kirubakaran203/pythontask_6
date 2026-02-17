import random

data = list(map(int, input("Enter dataset values: ").split()))
sample_size = int(input("Enter sample size: "))

sample = random.sample(data, sample_size)
print("Random Sample:", sample)
