# Simple To-Do List Application (CLI)

tasks = []

def show_menu():
    print("\n--- To-Do List Menu ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added successfully!")

def update_task():
    view_tasks()
    num = int(input("Enter task number to update: "))
    new_task = input("Enter new task: ")
    tasks[num - 1] = new_task
    print("Task updated successfully!")

def delete_task():
    view_tasks()
    num = int(input("Enter task number to delete: "))
    tasks.pop(num - 1)
    print("Task deleted successfully!")

while True:
    show_menu()
    choice = input("Enter choice (1-5): ")

    if choice == '1': view_tasks()
    elif choice == '2': add_task()
    elif choice == '3': update_task()
    elif choice == '4': delete_task()
    elif choice == '5':
        print("Exiting To-Do App. Goodbye!")
        break
    else:
        print("Invalid choice, try again!")
import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task")

def delete_task():
    try:
        index = listbox.curselection()
        listbox.delete(index)
    except:
        messagebox.showwarning("Warning", "Select a task to delete")

def clear_all():
    listbox.delete(0, tk.END)

# Window setup
root = tk.Tk()
root.title("To-Do List App")

frame = tk.Frame(root)
frame.pack(pady=10)

listbox = tk.Listbox(frame, width=40, height=10)
listbox.pack(side=tk.LEFT)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

entry = tk.Entry(root, width=40)
entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task).pack(pady=5)
tk.Button(root, text="Clear All", command=clear_all).pack(pady=5)

root.mainloop()
