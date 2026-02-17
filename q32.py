import sys

required_version = int(input("Enter required Python major version: "))
current_version = sys.version_info.major

print("Current Python Version:", current_version)

if current_version != required_version:
    print("System requirements not met. Exiting.")
    exit()

print("Environment supported. Deployment continues.")
