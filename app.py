#!/usr/bin/env python3
"""A simple command-line task manager."""

tasks = []


def add_task(description):
    """Add a new task."""
    if not description.strip():
        print("Error: Task description cannot be empty.")
        return

    tasks.append({"description": description.strip(), "completed": False})
    print(f"Task added: {description.strip()}")


def list_tasks():
    """Display all tasks."""
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")
    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. [{status}] {task['description']}")


def complete_task(task_number):
    """Mark a task as completed."""
    if task_number < 1 or task_number > len(tasks):
        print("Error: Invalid task number.")
        return

    tasks[task_number - 1]["completed"] = True
    print("Task marked as completed.")


def main():
    """Run the task manager."""
    while True:
        print("\n===== Task Manager =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            description = input("Enter task description: ")
            add_task(description)

        elif choice == "2":
            list_tasks()

        elif choice == "3":
            try:
                number = int(input("Enter task number: "))
                complete_task(number)
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
