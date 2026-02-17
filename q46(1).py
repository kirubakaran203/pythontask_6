import statistics

results = list(map(int, input("Enter training results: ").split()))

print("Performance Variation:", statistics.pstdev(results))
