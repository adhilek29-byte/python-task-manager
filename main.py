tasks = []  # Start with an empty list to hold all tasks

while True:  # Keep showing the menu until the user picks 3
    print("\n===== TASK MANAGER =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. delete task")
    print("4. Exit")

    choice = input("Enter choice: ").strip() # Read what the user typed

    if choice == "1":
        task = input("Enter task: ").strip()
        if task:
            tasks.append(task)  # Put the new task at the end of the list
            print("Task added successfully!")
        else:
            print("Task cannot be empty!")

    elif choice == "2":
        if not tasks:  # Check if the list is empty
            print("No tasks yet.")
        else:
            for i, task in enumerate(tasks, start=1):  # Show each task with a number
                print(f"{i}. {task}")
    elif choice == "3":
        if not tasks:
            print("No tasks to delete.")
        else:
            try:
                task_number = int(input("Enter task number: "))

            except ValueError:
                print("Please enter a valid integer.")

            else:
                if 1 <= task_number <= len(tasks):
                    deleted_task = tasks.pop(task_number - 1)
                    print(f"Deleted task: {deleted_task}")
                else:
                    print("Invalid task number!")



    elif choice == "4":
        print("Goodbye!")
        break  # Stop the while loop and end the program

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")    