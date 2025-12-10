import tkinter as tk
from tkinter import ttk, messagebox

def calculate_interest():
    try:
        p = float(principal_entry.get())
        r = float(rate_entry.get())
        t = float(time_entry.get())

        interest = (p * r * t) / 100
        total = p + interest

        result_label.config(
            text=f"Simple Interest: ₹{interest:.2f}\nTotal Amount: ₹{total:.2f}",
            foreground="green"
        )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers only!")


# ---------------- UI -----------------

root = tk.Tk()
root.title("Interest Calculator")
root.geometry("360x350")
root.resizable(False, False)

title = ttk.Label(root, text="Simple Interest Calculator", font=("Arial", 16))
title.pack(pady=15)

# Principal
principal_frame = ttk.Frame(root)
principal_frame.pack(pady=5)
ttk.Label(principal_frame, text="Principal (₹): ", font=("Arial", 12)).pack(side=tk.LEFT)
principal_entry = ttk.Entry(principal_frame, width=20)
principal_entry.pack(side=tk.LEFT)

# Rate
rate_frame = ttk.Frame(root)
rate_frame.pack(pady=5)
ttk.Label(rate_frame, text="Rate (%): ", font=("Arial", 12)).pack(side=tk.LEFT)
rate_entry = ttk.Entry(rate_frame, width=20)
rate_entry.pack(side=tk.LEFT)

# Time
time_frame = ttk.Frame(root)
time_frame.pack(pady=5)
ttk.Label(time_frame, text="Time (years): ", font=("Arial", 12)).pack(side=tk.LEFT)
time_entry = ttk.Entry(time_frame, width=20)
time_entry.pack(side=tk.LEFT)

# Button
btn = ttk.Button(root, text="Calculate Interest", command=calculate_interest)
btn.pack(pady=15)

# Result label
result_label = ttk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

root.mainloop()
