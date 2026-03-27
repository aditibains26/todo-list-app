import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("✨ To-Do List Application")
root.geometry("500x600")
root.config(bg="#ffe6f0")  # soft pink background

# Fonts
TITLE_FONT = ("Arial", 20, "bold")
TEXT_FONT = ("Arial", 14)

# Title
title = tk.Label(root, text="My To-Do List ", font=TITLE_FONT, bg="#ffe6f0", fg="#cc0066")
title.pack(pady=10)

# Frame for input
frame = tk.Frame(root, bg="#ffe6f0")
frame.pack(pady=10)

# Entry box
task_entry = tk.Entry(frame, width=25, font=TEXT_FONT)
task_entry.grid(row=0, column=0, padx=10)

# Add Task Function
def add_task():
    task = task_entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

# Delete Task Function
def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete!")

# Mark Complete Function
def mark_complete():
    try:
        selected = listbox.curselection()[0]
        task = listbox.get(selected)
        listbox.delete(selected)
        listbox.insert(selected, "✔ " + task)
    except:
        messagebox.showwarning("Warning", "Please select a task!")

# Clear All Function
def clear_all():
    confirm = messagebox.askyesno("Confirm", "Delete all tasks?")
    if confirm:
        listbox.delete(0, tk.END)

# Buttons
add_btn = tk.Button(frame, text="Add Task", width=12, command=add_task, bg="#ff99cc", font=TEXT_FONT)
add_btn.grid(row=0, column=1, padx=5)

# Listbox + Scrollbar
list_frame = tk.Frame(root)
list_frame.pack(pady=20)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(list_frame, width=40, height=15, font=TEXT_FONT, yscrollcommand=scrollbar.set)
listbox.pack()

scrollbar.config(command=listbox.yview)

# Bottom Buttons
btn_frame = tk.Frame(root, bg="#ffe6f0")
btn_frame.pack(pady=10)

delete_btn = tk.Button(btn_frame, text="Delete", width=10, command=delete_task, bg="#ff4d88", font=TEXT_FONT)
delete_btn.grid(row=0, column=0, padx=5)

complete_btn = tk.Button(btn_frame, text="Complete", width=10, command=mark_complete, bg="#66ccff", font=TEXT_FONT)
complete_btn.grid(row=0, column=1, padx=5)

clear_btn = tk.Button(btn_frame, text="Clear All", width=10, command=clear_all, bg="#ff6666", font=TEXT_FONT)
clear_btn.grid(row=0, column=2, padx=5)

# Run app
root.mainloop()