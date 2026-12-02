"""
Command-line To-Do List.

Tasks live in a list while the program is running.
Each task is a dictionary with a name and a done flag.
"""


def show_menu():
    """Print the menu choices."""
    print()
    print("To-Do List")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark a task as completed")
    print("4. Exit")


def add_task(tasks):
    """Ask for a task name and store it if it is not empty."""
    name = input("Enter the task name: ").strip()

    # strip() removes spaces at both ends. If nothing is left, the name is empty.
    if name == "":
        print("Task name cannot be empty.")
        return

    # A new task starts as not done.
    task = {"name": name, "done": False}
    tasks.append(task)
    print("Task added.")


def view_tasks(tasks):
    """Print every task, or a message when the list is empty."""
    if len(tasks) == 0:
        print("No tasks yet.")
        return

    print("Your tasks:")
    # enumerate starts counting at 1 so the numbers match what the user sees.
    for number, task in enumerate(tasks, start=1):
        if task["done"]:
            status = "completed"
        else:
            status = "pending"
        print(f"{number}. [{status}] {task['name']}")


def mark_completed(tasks):
    """Mark one task as completed after checking the task number."""
    if len(tasks) == 0:
        print("No tasks to mark as completed.")
        return

    view_tasks(tasks)
    choice = input("Enter the task number to mark as completed: ").strip()

    # The menu and task numbers are typed as text. int() turns "1" into the number 1.
    try:
        number = int(choice)
    except ValueError:
        print("Invalid task number.")
        return

    # Screen numbers start at 1. List positions start at 0, so we subtract 1.
    if number < 1 or number > len(tasks):
        print("Invalid task number.")
        return

    task = tasks[number - 1]
    if task["done"]:
        print("This task is already completed.")
        return

    task["done"] = True
    print("Task marked as completed.")


def main():
    """Show the menu until the user chooses Exit."""
    # Created once, before the loop, so tasks stay available on every menu turn.
    tasks = []

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            # Letters, blank input, and numbers outside 1-4 all land here.
            print("Please choose 1, 2, 3, or 4.")


# This runs main() only when you start this file directly.
if __name__ == "__main__":
    main()
