tasks = []  # Start with an empty list to hold all tasks

while True:  # Keep showing the menu until the user picks 3
    print("\n===== TASK MANAGER =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")

    choice = input("Enter choice: ")  # Read what the user typed

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)  # Put the new task at the end of the list
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:  # Check if the list is empty
            print("No tasks yet.")
        else:
            number = 1
            for task in tasks:
                print(f"{number}. {task}")
                number = number + 1  # Move to the next number

    elif choice == "3":
        print("Goodbye!")
        break  # Stop the while loop and end the program

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")