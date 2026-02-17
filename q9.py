import statistics

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

avg = statistics.mean(numbers)
spread = statistics.pstdev(numbers)

print("Average:", avg)
print("Spread:", spread)
