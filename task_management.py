import json
import os
from datetime import datetime
from tabulate import tabulate

TASKS_FILE = 'tasks.json'

# Load existing tasks or create a new file
def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

# 🧾 Display table of tasks
def show_tasks_table(tasks):
    if not tasks:
        print("No tasks found.")
        return

    table = []
    for i, task in enumerate(tasks, 1):
        status = "✅ Done" if task['completed'] else "🕒 Pending"
        table.append([
            i,
            task['description'],
            task['due_date'],
            task['priority'].capitalize(),
            status
        ])

    headers = ["No.", "Description", "Due Date", "Priority", "Status"]
    print(tabulate(table, headers=headers, tablefmt="fancy_grid"))

# 🔧 Menu
def menu():
    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Completed")
        print("4. Edit Task")
        print("5. Delete Task")
        print("6. Search Tasks")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            mark_completed()
        elif choice == '4':
            edit_task()
        elif choice == '5':
            delete_task()
        elif choice == '6':
            search_task()
        elif choice == '7':
            print("Bye!")
            break
        else:
            print("Invalid choice.")

# 📌 Add a task
def add_task():
    desc = input("Enter task description: ")
    due = input("Enter due date (YYYY-MM-DD): ")
    priority = input("Priority (high/medium/low): ").lower()
    task = {
        'description': desc,
        'due_date': due,
        'completed': False,
        'priority': priority
    }
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added.")

# 📋 List all tasks
def list_tasks():
    tasks = load_tasks()
    show_tasks_table(tasks)

# ✅ Mark task as completed
def mark_completed():
    tasks = load_tasks()
    show_tasks_table(tasks)
    i = int(input("Enter task number to mark as completed: ")) - 1
    if 0 <= i < len(tasks):
        tasks[i]['completed'] = True
        save_tasks(tasks)
        print("Task marked as completed.")
    else:
        print("Invalid task number.")

# ✏️ Edit task
def edit_task():
    tasks = load_tasks()
    show_tasks_table(tasks)
    i = int(input("Enter task number to edit: ")) - 1
    if 0 <= i < len(tasks):
        new_desc = input("Enter new description: ")
        tasks[i]['description'] = new_desc
        save_tasks(tasks)
        print("Task updated.")
    else:
        print("Invalid task number.")

# ❌ Delete task
def delete_task():
    tasks = load_tasks()
    show_tasks_table(tasks)
    i = int(input("Enter task number to delete: ")) - 1
    if 0 <= i < len(tasks):
        tasks.pop(i)
        save_tasks(tasks)
        print("Task deleted.")
    else:
        print("Invalid task number.")

# 🔍 Search task
def search_task():
    keyword = input("Enter keyword to search: ").lower()
    tasks = load_tasks()
    filtered = [t for t in tasks if keyword in t['description'].lower()]
    show_tasks_table(filtered)

# Run the CLI
if __name__ == "__main__":
    menu()
