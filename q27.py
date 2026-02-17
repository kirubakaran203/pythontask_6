from datetime import datetime

exp_name = input("Enter experiment name: ")

start = datetime.now()
input("Press Enter to end experiment...")
end = datetime.now()

print("Experiment:", exp_name)
print("Start Time:", start)
print("End Time:", end)
