tasks = []  # Start with an empty list to hold all tasks

while True:  # Keep showing the menu until the user picks 3
    print("\n===== TASK MANAGER =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")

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
        print("Goodbye!")
        break  # Stop the while loop and end the program

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")