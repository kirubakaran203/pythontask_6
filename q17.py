import statistics

scores = list(map(int, input("Enter scores: ").split()))

avg = statistics.mean(scores)
variation = statistics.pstdev(scores)

print("Average Score:", avg)
print("Variation:", variation)
