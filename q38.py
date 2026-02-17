config = input("Enter configuration mode (debug/release): ").lower()

if config == "debug":
    print("Running in DEBUG mode")
elif config == "release":
    print("Running in RELEASE mode")
else:
    print("Invalid configuration")
