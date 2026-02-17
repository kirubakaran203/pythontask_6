import os

folder = input("Enter output folder name: ")

if not os.path.exists(folder):
    os.makedirs(folder)
    print("Folder created")
else:
    print("Folder already exists")
