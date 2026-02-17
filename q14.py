import random

items = input("Enter items separated by comma: ").split(",")

item = random.choice(items)
print("Recommended item:", item.strip())
