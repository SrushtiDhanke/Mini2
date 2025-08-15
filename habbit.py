import tkinter as tk
from tkinter import messagebox
import datetime
import os

FILENAME = "habits.txt"
habits = []

# Load habits from file if exists
if os.path.exists(FILENAME):
    with open(FILENAME, "r") as f:
        for line in f:
            habits.append(line.strip())

# Save habits to file
def save_habits():
    with open(FILENAME, "w") as f:
        for habit in habits:
            f.write(habit + "\n")

# Add habit
def add_habit():
    name = habit_entry.get()
    if name.strip() == "":
        messagebox.showwarning("Warning", "Please enter a habit.")
    else:
        today = datetime.date.today().strftime("%d-%m-%Y")
        entry = f"{today} - {name}"
        habits.append(entry)
        habit_list.insert(tk.END, entry)
        habit_entry.delete(0, tk.END)
        update_count()
        save_habits()

# Mark as done
def mark_done():
    try:
        index = habit_list.curselection()[0]
        habits[index] += " ✅"
        habit_list.delete(index)
        habit_list.insert(index, habits[index])
        save_habits()
    except:
        messagebox.showinfo("Info", "Select a habit to mark as done.")

# Delete selected habit
def delete_habit():
    try:
        index = habit_list.curselection()[0]
        habit_list.delete(index)
        habits.pop(index)
        update_count()
        save_habits()
    except:
        messagebox.showinfo("Info", "Select a habit to delete.")

# Clear all habits
def clear_all():
    if messagebox.askyesno("Confirm", "Delete all habits?"):
        habits.clear()
        habit_list.delete(0, tk.END)
        update_count()
        save_habits()

# Update count label
def update_count():
    count_label.config(text=f"Total Habits: {len(habits)}")

# Main window
root = tk.Tk()
root.title("Habit Tracker")
root.geometry("320x400")

# Input
tk.Label(root, text="Enter Habit:").pack(pady=5)
habit_entry = tk.Entry(root, width=30)
habit_entry.pack(pady=5)

# Buttons
tk.Button(root, text="Add Habit", command=add_habit).pack(pady=3)
tk.Button(root, text="Mark as Done", command=mark_done).pack(pady=3)
tk.Button(root, text="Delete Habit", command=delete_habit).pack(pady=3)
tk.Button(root, text="Clear All", command=clear_all).pack(pady=3)

# Listbox
habit_list = tk.Listbox(root, width=40, height=10)
habit_list.pack(pady=10)

# Load habits into listbox
for h in habits:
    habit_list.insert(tk.END, h)

# Count label
count_label = tk.Label(root, text=f"Total Habits: {len(habits)}")
count_label.pack()

root.mainloop()