import sys

required_major = int(input("Enter required Python major version: "))

current_version = sys.version_info.major

print("Current Python Version:", current_version)

if current_version != required_major:
    print("Unsupported Python version. Stopping execution.")
    exit()
else:
    print("Python version supported.")
