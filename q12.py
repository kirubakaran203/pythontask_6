choice = input("Enter command (start/stop): ").lower()

if choice == "start":
    print("Program started")
elif choice == "stop":
    print("Program stopped")
else:
    print("Unknown command")
