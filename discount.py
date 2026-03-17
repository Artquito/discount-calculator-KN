import tkinter as tk
from tkinter import ttk, messagebox


def calculate_final_price():
    try:
        original_price = float(price_var.get())
        discount_percent = float(discount_var.get())

        if original_price < 0 or discount_percent < 0:
            raise ValueError("Values cannot be negative.")
        if discount_percent > 100:
            raise ValueError("Discount cannot be more than 100%.")

        discount_amount = original_price * (discount_percent / 100)
        final_price = original_price - discount_amount

        discount_amount_var.set(f"{discount_amount:,.2f}")
        final_price_var.set(f"{final_price:,.2f}")
    except ValueError as e:
        messagebox.showerror("Invalid input", str(e))


def clear_fields():
    price_var.set("")
    discount_var.set("")
    discount_amount_var.set("")
    final_price_var.set("")


root = tk.Tk()
root.title("Discount & Price Calculator")
root.geometry("380x240")
root.resizable(False, False)

main = ttk.Frame(root, padding=16)
main.pack(fill="both", expand=True)

price_var = tk.StringVar()
discount_var = tk.StringVar()
discount_amount_var = tk.StringVar()
final_price_var = tk.StringVar()

# Inputs
ttk.Label(main, text="Original Price:").grid(row=0, column=0, sticky="w", pady=6)
price_entry = ttk.Entry(main, textvariable=price_var, width=24)
price_entry.grid(row=0, column=1, pady=6)

ttk.Label(main, text="Discount (%):").grid(row=1, column=0, sticky="w", pady=6)
discount_entry = ttk.Entry(main, textvariable=discount_var, width=24)
discount_entry.grid(row=1, column=1, pady=6)

# Buttons
button_frame = ttk.Frame(main)
button_frame.grid(row=2, column=0, columnspan=2, pady=12)

ttk.Button(button_frame, text="Calculate", command=calculate_final_price).pack(side="left", padx=5)
ttk.Button(button_frame, text="Clear", command=clear_fields).pack(side="left", padx=5)

# Outputs
ttk.Label(main, text="Discount Amount:").grid(row=3, column=0, sticky="w", pady=6)
ttk.Entry(main, textvariable=discount_amount_var, width=24, state="readonly").grid(row=3, column=1, pady=6)

ttk.Label(main, text="Final Price:").grid(row=4, column=0, sticky="w", pady=6)
ttk.Entry(main, textvariable=final_price_var, width=24, state="readonly").grid(row=4, column=1, pady=6)

price_entry.focus()
root.mainloop()
