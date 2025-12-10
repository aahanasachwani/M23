import tkinter as tk
from tkinter import ttk
import re

def check_strength():
    password = entry.get()
    strength = 0
    details = []

    # Check length
    if len(password) >= 8:
        strength += 1
        details.append("✔ Length OK")
    else:
        details.append("✖ At least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        strength += 1
        details.append("✔ Uppercase letter")
    else:
        details.append("✖ Add an uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        strength += 1
        details.append("✔ Lowercase letter")
    else:
        details.append("✖ Add a lowercase letter")

    # Digit
    if re.search(r"\d", password):
        strength += 1
        details.append("✔ Number")
    else:
        details.append("✖ Add a number")

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
        details.append("✔ Special character")
    else:
        details.append("✖ Add a special character")

    # Determine final strength label
    if strength <= 2:
        result = "Weak"
        color = "red"
    elif strength == 3 or strength == 4:
        result = "Medium"
        color = "orange"
    else:
        result = "Strong"
        color = "green"

    strength_label.config(text=f"Strength: {result}", foreground=color)
    details_label.config(text="\n".join(details))


# ------------------------ UI ------------------------

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x300")
root.resizable(False, False)

title = ttk.Label(root, text="Password Strength Checker", font=("Arial", 16))
title.pack(pady=10)

entry = ttk.Entry(root, width=30, show="*")
entry.pack(pady=10)

btn = ttk.Button(root, text="Check Strength", command=check_strength)
btn.pack(pady=5)

strength_label = ttk.Label(root, text="Strength: ", font=("Arial", 14))
strength_label.pack(pady=10)

details_label = ttk.Label(root, text="", font=("Arial", 10))
details_label.pack(pady=10)

root.mainloop()
