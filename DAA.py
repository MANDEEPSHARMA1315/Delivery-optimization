import tkinter as tk
from tkinter import messagebox, ttk

# -----------------------------
# Knapsack Function (Dynamic Programming)
# -----------------------------
def knapsack(weights, profits, capacity, names):
    n = len(weights)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Build DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(profits[i-1] + dp[i-1][w - weights[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]

    # Traceback for selected items
    selected_items = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(names[i-1])
            w -= weights[i-1]

    selected_items.reverse()
    return dp[n][capacity], selected_items

# -----------------------------
# GUI Functions
# -----------------------------
deliveries = []

def add_delivery():
    name = name_entry.get()
    weight = weight_entry.get()
    profit = profit_entry.get()

    if not name or not weight or not profit:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    try:
        weight = int(weight)
        profit = int(profit)
    except ValueError:
        messagebox.showwarning("Invalid Input", "Weight and Profit must be numbers.")
        return

    deliveries.append((name, weight, profit))
    tree.insert("", tk.END, values=(name, weight, profit))
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    profit_entry.delete(0, tk.END)

def optimize():
    if not deliveries:
        messagebox.showwarning("No Data", "Please add at least one delivery.")
        return

    try:
        capacity = int(capacity_entry.get())
    except ValueError:
        messagebox.showwarning("Invalid Capacity", "Enter a valid number for capacity.")
        return

    names = [d[0] for d in deliveries]
    weights = [d[1] for d in deliveries]
    profits = [d[2] for d in deliveries]

    max_profit, selected = knapsack(weights, profits, capacity, names)
    result_text.set(f"Maximum Profit: ₹{max_profit}\nSelected Deliveries: {', '.join(selected)}")

# -----------------------------
# GUI Design
# -----------------------------
root = tk.Tk()
root.title("🚚 Delivery Optimization (Knapsack)")
root.geometry("700x600")
root.config(bg="#f0f4f7")

title = tk.Label(root, text="Delivery Optimization using Knapsack Algorithm", font=("Arial", 16, "bold"), bg="#f0f4f7", fg="#2c3e50")
title.pack(pady=10)

frame = tk.Frame(root, bg="#f0f4f7")
frame.pack(pady=5)

tk.Label(frame, text="Delivery Name:", bg="#f0f4f7").grid(row=0, column=0, padx=5, pady=5)
tk.Label(frame, text="Weight (kg):", bg="#f0f4f7").grid(row=0, column=1, padx=5, pady=5)
tk.Label(frame, text="Profit (₹):", bg="#f0f4f7").grid(row=0, column=2, padx=5, pady=5)

name_entry = tk.Entry(frame)
name_entry.grid(row=1, column=0, padx=5)
weight_entry = tk.Entry(frame)
weight_entry.grid(row=1, column=1, padx=5)
profit_entry = tk.Entry(frame)
profit_entry.grid(row=1, column=2, padx=5)

add_btn = tk.Button(frame, text="Add Delivery", command=add_delivery, bg="#3498db", fg="white", width=15)
add_btn.grid(row=1, column=3, padx=10)

# Table for deliveries
tree_frame = tk.Frame(root)
tree_frame.pack(pady=10)
columns = ("Name", "Weight", "Profit")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=8)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=150)
tree.pack()

# Capacity input
capacity_frame = tk.Frame(root, bg="#f0f4f7")
capacity_frame.pack(pady=10)
tk.Label(capacity_frame, text="Vehicle Capacity (kg):", bg="#f0f4f7").pack(side=tk.LEFT, padx=5)
capacity_entry = tk.Entry(capacity_frame)
capacity_entry.pack(side=tk.LEFT, padx=5)

optimize_btn = tk.Button(root, text="Optimize Deliveries", command=optimize, bg="#27ae60", fg="white", font=("Arial", 12, "bold"))
optimize_btn.pack(pady=10)

result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, font=("Arial", 12), bg="#f0f4f7", fg="#2c3e50", justify="center")
result_label.pack(pady=20)

root.mainloop()
