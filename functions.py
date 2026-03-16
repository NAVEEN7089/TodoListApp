from data import tasks, save_tasks

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    save_tasks()
    print("Task added successfully.\n")

def delete_task():
    display_tasks()
    task_number = int(input("Enter task number to delete: "))
    if 1 <= task_number <= len(tasks):
        del tasks[task_number-1]
        save_tasks()
        print("Task deleted successfully.\n")
    else:
        print("Invalid task number.\n")

def update_task():
    display_tasks()
    task_number = int(input("Enter task number to update: "))
    if 1 <= task_number <= len(tasks):
        task = input("Enter new task: ")
        tasks[task_number-1] = task
        save_tasks()
        print("Task updated successfully.\n")
    else:
        print("Invalid task number.\n")

def display_tasks():
    if not tasks:
        print("No tasks found.\n")
    else:
        print("Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print()