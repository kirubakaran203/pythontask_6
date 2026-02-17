import os

path = input("Enter directory path: ")

if os.path.exists(path):
    files = os.listdir(path)
    print("Available resources:")
    for f in files:
        print(f)
else:
    print("Invalid path")
