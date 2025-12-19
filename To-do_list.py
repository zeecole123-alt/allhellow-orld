tasks = []  # Empty list to store tasks
completed_tasks = []

while True:
    print("\n=== TO-DO LIST ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Mark task complete")
    print("5. Quit")

    choice = input("\nWhat would you like to do? ")

    if choice == "1":
        print("Add task selected")
        add = input('What tasks would you like to add?')
        tasks.append(add)
        print(f'This is your current To-do list, \n{tasks}')
    elif choice == "2":
        print("View tasks selected")
        print(f'{tasks}')
    elif choice == "3":
        print("Remove task selected")
        remove = input('What would you like to remove?')
        tasks.remove(remove)
        print(f'This is your current To-do list, \n{tasks}')
    elif choice == "4":
        print("Mark complete selected")
        complete = input('What task is completed')
        if complete in tasks:  # This means it only rus if the item was in the list
            completed_tasks.append(complete)
            tasks.remove(complete)
            print(f'These are your completed tasks, \n{completed_tasks}')
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
