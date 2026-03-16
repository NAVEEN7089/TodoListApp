from functions import add_task, delete_task, update_task, display_tasks

def main():
    print("Welcome to To-Do List App!\n")
    while True:
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Update Task")
        print("4. Display Tasks")
        print("5. Quit")

        choice = input("Enter choice (1-5): ")
        print()
        
        if choice == '1':
            add_task()
        elif choice == '2':
            delete_task()
        elif choice == '3':
            update_task()
        elif choice == '4':
            display_tasks()
        elif choice == '5':
            print("Exiting the app. Bye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()