import json
import os

TODO_FILE = 'todo_list.json'

def load_tasks():
    if not os.path.exists(TODO_FILE):
        return []
    try:
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    with open(TODO_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task(tasks):
    title = input("Enter task title: ").strip()
    if title:
        tasks.append({"title": title, "completed": False})
        print(f"Task '{title}' added successfully!")
    else:
        print("Task title cannot be empty.")

def view_tasks(tasks):
    if not tasks:
        print("\nYour To-Do List is empty.")
        return
    
    print("\n--- Your To-Do List ---")
    for i, task in enumerate(tasks):
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{i + 1}. {status} {task['title']}")
    print("-----------------------")

def update_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    
    try:
        task_num = int(input("Enter task number to update: ")) - 1
        if 0 <= task_num < len(tasks):
            print("1. Mark as completed")
            print("2. Mark as incompleted")
            print("3. Edit task title")
            choice = input("Enter your choice: ")
            
            if choice == '1':
                tasks[task_num]["completed"] = True
                print("Task marked as completed.")
            elif choice == '2':
                tasks[task_num]["completed"] = False
                print("Task marked as uncompleted.")
            elif choice == '3':
                new_title = input("Enter new title: ").strip()
                if new_title:
                    tasks[task_num]["title"] = new_title
                    print("Task title updated.")
                else:
                    print("Title cannot be empty.")
            else:
                print("Invalid choice.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
        
    try:
        task_num = int(input("Enter task number to delete: ")) - 1
        if 0 <= task_num < len(tasks):
            deleted_task = tasks.pop(task_num)
            print(f"Task '{deleted_task['title']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    tasks = load_tasks()
    
    while True:
        print("\n=== To-Do List Menu ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            update_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("Exiting application. Your tasks have been saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number from 1 to 5.")
        
        # Save tasks after every operation to prevent data loss
        if choice in ['2', '3', '4']:
            save_tasks(tasks)

if __name__ == "__main__":
    main()
