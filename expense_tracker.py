import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
import matplotlib.pyplot as plt

# ------------------ CSV FILE SETUP ------------------
FILE = "expenses.csv"

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Amount"])

# ------------------ FUNCTIONS ------------------
def add_expense():
    category = category_var.get()
    amount = amount_var.get()

    if amount == "":
        messagebox.showerror("Error", "Enter an amount!")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Amount must be a number!")
        return

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([category, amount])

    amount_var.set("")
    load_expenses()

def delete_expense():
    selected = table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Select a row to delete!")
        return

    values = table.item(selected, "values")
    category, amount = values

    rows = []

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row != list(values):
                rows.append(row)

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    load_expenses()

def load_expenses():
    for row in table.get_children():
        table.delete(row)

    total = 0

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            table.insert("", tk.END, values=row)
            total += float(row[1])

    total_label.config(text=f"Total: ₹{total:.2f}")

def show_graph():
    categories = {}
    
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            category, amount = row
            amount = float(amount)
            categories[category] = categories.get(category, 0) + amount

    if not categories:
        messagebox.showinfo("Info", "No data to show!")
        return

    plt.figure(figsize=(6, 5))
    plt.bar(categories.keys(), categories.values(), color=["#4CAF50", "#2196F3", "#FFC107", "#FF5722"])
    plt.title("Expense Distribution")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")
    plt.show()

# ------------------ UI SETUP ------------------
root = tk.Tk()
root.title("Premium Expense Tracker")
root.geometry("600x550")
root.config(bg="#ECECEC")

# Glass effect frame
frame = tk.Frame(root, bg="white", relief="solid", bd=2)
frame.place(relx=0.5, rely=0.1, anchor="n", width=500, height=420)

# Title
tk.Label(frame, text="Expense Tracker", font=("Arial", 20, "bold"), bg="white").pack(pady=10)

# Input section
input_frame = tk.Frame(frame, bg="white")
input_frame.pack(pady=5)

tk.Label(input_frame, text="Category:", bg="white").grid(row=0, column=0, padx=5)
category_var = tk.StringVar(value="Food")
category_menu = ttk.Combobox(input_frame, textvariable=category_var, values=["Food", "Travel", "Shopping", "Bills", "Other"])
category_menu.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Amount (₹):", bg="white").grid(row=0, column=2, padx=5)
amount_var = tk.StringVar()
tk.Entry(input_frame, textvariable=amount_var, width=10).grid(row=0, column=3, padx=5)

tk.Button(input_frame, text="Add", bg="#4CAF50", fg="white", command=add_expense).grid(row=0, column=4, padx=5)

# Table
table = ttk.Treeview(frame, columns=("Category", "Amount"), show="headings", height=10)
table.heading("Category", text="Category")
table.heading("Amount", text="Amount (₹)")
table.pack(pady=10)

# Scrollbar
scroll = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
table.configure(yscroll=scroll.set)
scroll.pack(side="right", fill="y")

# Delete button
tk.Button(frame, text="Delete Selected", bg="#FF4444", fg="white", command=delete_expense).pack(pady=5)

# Total amount
total_label = tk.Label(root, text="Total: ₹0", font=("Arial", 16), bg="#ECECEC")
total_label.place(relx=0.5, rely=0.82, anchor="center")

# Graph button
tk.Button(root, text="Show Graph", bg="#2196F3", fg="white", command=show_graph).place(relx=0.5, rely=0.90, anchor="center")

load_expenses()
root.mainloop()
