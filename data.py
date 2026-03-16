import os

FILE_NAME = "tasks.txt"

# Load tasks from file
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as f:
        tasks = [line.strip() for line in f.readlines()]
else:
    tasks = []

# Save tasks to file
def save_tasks():
    with open(FILE_NAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")