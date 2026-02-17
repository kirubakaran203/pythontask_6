import random
import statistics

data = list(map(int, input("Enter dataset: ").split()))
sample_size = int(input("Enter sample size: "))

sample = random.sample(data, sample_size)

print("Sample:", sample)
print("Mean:", statistics.mean(sample))
print("Standard Deviation:", statistics.pstdev(sample))
