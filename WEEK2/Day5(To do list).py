#to do list
tasks = []# This creates an empty list to store tasks.# Infinite loop to keep showing the menu until the user chooses to exit.
while True:
    print("\n=== To-Do List CLI ===")  # Display the menu title.
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose: ")  # Get user’s menu choice.

    if choice == '1':
        task = input("Enter task: ")   # Ask for a new task.
        tasks.append(task)             # Add the task to the tasks list.
    elif choice == '2':
        for idx, task in enumerate(tasks, start=1):  # Show all tasks with a number. enumerate = gives you index + item in a loop.
            print(f"{idx}. {task}")
    elif choice == '3':
        num = int(input("Task number to remove: ")) - 1  # Get task number to remove (convert to index).
        if 0 <= num < len(tasks):                        # Check if the index is valid.
            tasks.pop(num)                               # Remove that task.
        else:
            print("Invalid number.")                     # Show error if invalid.
    elif choice == '4':
        break  # Exit the loop and end the program.
    else:
        print("Invalid choice.")  # For any invalid menu choice.




















