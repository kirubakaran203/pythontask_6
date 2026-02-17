import statistics

data = list(map(int, input("Enter report values: ").split()))

print("Summary (Mean):", statistics.mean(data))
print("Middle Value (Median):", statistics.median(data))
