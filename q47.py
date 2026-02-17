from datetime import datetime

task = input("Enter task name: ")

completion_time = datetime.now()
print(f"Task '{task}' completed at:", completion_time)
