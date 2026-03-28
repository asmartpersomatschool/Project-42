#Write a Python program to create an application to take inputs of the principal amount, time period, and rate of interest from the user, and return the simple interest and compound interest on the same principle using the Python Tkinter library.

import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get())
        time = float(time_entry.get())

        if principal <= 0 or rate <= 0 or time <= 0:
            messagebox.showerror("Invalid Input", "Principal, rate, and time must be positive numbers.")
            return

        simple_interest = (principal * rate * time) / 100

        amount_ci = principal * (pow((1 + rate / 100), time))
        compound_interest = amount_ci - principal

        simple_result_entry.delete(0, tk.END)
        simple_result_entry.insert(0, f"{simple_interest:,.2f}")
        
        compound_result_entry.delete(0, tk.END)
        compound_result_entry.insert(0, f"{compound_interest:,.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for all fields.")

def clear_fields():
    principal_entry.delete(0, tk.END)
    rate_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)
    simple_result_entry.delete(0, tk.END)
    compound_result_entry.delete(0, tk.END)
    principal_entry.focus_set()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Interest Calculator (Tkinter)")
    root.geometry("400x300")
    root.configure(background="#f0f0f0")

    frame = tk.Frame(root, bg="#f0f0f0", padx=10, pady=10)
    frame.pack(expand=True, fill='both')

    tk.Label(frame, text="Principal Amount (Rs):", bg="#f0f0f0").grid(row=0, column=0, pady=5, sticky=tk.W)
    principal_entry = tk.Entry(frame, width=20)
    principal_entry.grid(row=0, column=1, pady=5)

    tk.Label(frame, text="Rate of Interest (%):", bg="#f0f0f0").grid(row=1, column=0, pady=5, sticky=tk.W)
    rate_entry = tk.Entry(frame, width=20)
    rate_entry.grid(row=1, column=1, pady=5)

    tk.Label(frame, text="Time Period (Years):", bg="#f0f0f0").grid(row=2, column=0, pady=5, sticky=tk.W)
    time_entry = tk.Entry(frame, width=20)
    time_entry.grid(row=2, column=1, pady=5)

    calculate_button = tk.Button(frame, text="Calculate", command=calculate_interest, bg="#4CAF50", fg="white")
    calculate_button.grid(row=3, column=0, pady=10, padx=5, sticky=tk.E+tk.W)

    clear_button = tk.Button(frame, text="Clear", command=clear_fields, bg="#f44336", fg="white")
    clear_button.grid(row=3, column=1, pady=10, padx=5, sticky=tk.E+tk.W)

    tk.Label(frame, text="Simple Interest (Rs):", bg="#f0f0f0").grid(row=4, column=0, pady=5, sticky=tk.W)
    simple_result_entry = tk.Entry(frame, width=20, state='normal') # Can change to 'readonly' if preferred
    simple_result_entry.grid(row=4, column=1, pady=5)

    tk.Label(frame, text="Compound Interest (Rs):", bg="#f0f0f0").grid(row=5, column=0, pady=5, sticky=tk.W)
    compound_result_entry = tk.Entry(frame, width=20, state='normal')
    compound_result_entry.grid(row=5, column=1, pady=5)

    root.mainloop()