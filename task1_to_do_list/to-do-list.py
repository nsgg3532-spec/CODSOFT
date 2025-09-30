import tkinter as tk
from tkinter import messagebox

def add_task():
    task = task_entry.get()
    if task != "":
        tasks_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected_task = tasks_listbox.curselection()[0]
        tasks_listbox.delete(selected_task)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def update_task():
    try:
        selected_task = tasks_listbox.curselection()[0]
        new_task = task_entry.get()
        if new_task != "":
            tasks_listbox.delete(selected_task)
            tasks_listbox.insert(selected_task, new_task)
            task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a new task!")
    except:
        messagebox.showwarning("Warning", "Please select a task to update!")

# Main Window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")
root.config(bg="#f0f0f0")

# Heading
heading = tk.Label(root, text="To-Do List", font=("Arial", 18, "bold"), bg="#f0f0f0")
heading.pack(pady=10)

# Task Entry
task_entry = tk.Entry(root, width=30, font=("Arial", 12))
task_entry.pack(pady=5)

# Buttons
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=5)

add_button = tk.Button(button_frame, text="Add Task", width=10, command=add_task, bg="#4CAF50", fg="white")
add_button.grid(row=0, column=0, padx=5)

update_button = tk.Button(button_frame, text="Update Task", width=12, command=update_task, bg="#2196F3", fg="white")
update_button.grid(row=0, column=1, padx=5)

delete_button = tk.Button(button_frame, text="Delete Task", width=10, command=delete_task, bg="#f44336", fg="white")
delete_button.grid(row=0, column=2, padx=5)

# Task List
tasks_listbox = tk.Listbox(root, width=40, height=10, font=("Arial", 12))
tasks_listbox.pack(pady=10)

# Run
root.mainloop()