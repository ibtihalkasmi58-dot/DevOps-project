# Created by: Ibtihal

tasks = []


def add_task():
    task = input("Enter a new task: ").strip()

    if task:
        tasks.append({
            "name": task,
            "status": "Pending"
        })
        print("Task added successfully!")
    else:
        print("Task name cannot be empty.")


def show_tasks():
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n--- Task List ---")

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']} - {task['status']}")


def complete_task():
    show_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["status"] = "Completed"
            print("Task completed successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def show_statistics():
    total = len(tasks)
    completed = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )
    pending = total - completed

    print("\n--- Task Statistics ---")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {completed}")
    print(f"Pending tasks: {pending}")


def main():
    while True:
        print("\n===== DevOps Task Manager =====")
        print("1. Add a task")
        print("2. Show all tasks")
        print("3. Complete a task")
        print("4. Show statistics")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            show_statistics()
        elif choice == "5":
            print("Thank you for using DevOps Task Manager!")
            break
        else:
            print("Invalid choice. Try again.")


if name == "main":
    main()
