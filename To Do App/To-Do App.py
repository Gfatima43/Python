# To-Do List
import os

# File name where tasks will be stored
FILE_NAME = "tasks.txt"


# Load tasks from file
def load_tasks():
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
    return tasks


# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


# Display tasks
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found!\n")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()


# Add task
def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added!\n")


# Update task
def update_task(tasks):
    show_tasks(tasks)
    if tasks:
        try:
            num = int(input("Enter task number to update: "))
            if 1 <= num <= len(tasks):
                new_task = input("Enter updated task: ")
                tasks[num - 1] = new_task
                save_tasks(tasks)
                print("✏️ Task updated!\n")
            else:
                print("❌ Invalid task number!\n")
        except ValueError:
            print("❌ Please enter a valid number!\n")


# Delete task
def delete_task(tasks):
    show_tasks(tasks)
    if tasks:
        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                save_tasks(tasks)
                print(f"🗑️ Task '{removed}' deleted!\n")
            else:
                print("❌ Invalid task number!\n")
        except ValueError:
            print("❌ Please enter a valid number!\n")


# Main program loop
def main():
    tasks = load_tasks()

    while True:
        print("📋 To-Do List Menu")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 Goodbye! Tasks saved.")
            break
        else:
            print("❌ Invalid choice, try again!\n")


if __name__ == "__main__":
    main()