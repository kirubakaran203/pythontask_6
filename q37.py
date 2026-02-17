import statistics

scores = list(map(int, input("Enter evaluation scores: ").split()))

std_dev = statistics.pstdev(scores)
print("Consistency (Standard Deviation):", std_dev)
