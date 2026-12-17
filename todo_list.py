import json

filename = "tasks.json"

try:
    with open(filename, "r") as file:
        tasks = json.load(file)
except FileNotFoundError:
    tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        for i, task in enumerate(tasks):
            status = "Done" if task["completed"] else "Pending"
            print(i + 1, task["name"], "-", status)

    elif choice == "2":
        name = input("Enter task: ")
        tasks.append({"name": name, "completed": False})

    elif choice == "3":
        for i, task in enumerate(tasks):
            print(i + 1, task["name"])

        number = int(input("Task number: "))

        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
        else:
            print("Invalid task number.")

    elif choice == "4":
        for i, task in enumerate(tasks):
            print(i + 1, task["name"])

        number = int(input("Task number: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed!")
        else:
            print("Invalid task number.")

    elif choice == "5":
        with open(filename, "w") as file:
            json.dump(tasks, file, indent=4)

        print("Tasks saved. Goodbye!")
        break

    else:
        print("Invalid choice.")