"""Desktop quote calculator with a testable calculation function."""
import tkinter as tk
from tkinter import ttk, messagebox

def quote(quantity_text, price_text, member):
    try:
        quantity = int(quantity_text)
        price = float(price_text)
    except ValueError as error:
        raise ValueError("Enter a whole quantity and a numeric price") from error
    if quantity <= 0 or price < 0:
        raise ValueError("Quantity must be positive and price nonnegative")
    subtotal = quantity * price
    discount = subtotal * (0.10 if member else 0.0)
    delivery = 0.0 if subtotal - discount >= 500 else 40.0
    return subtotal, discount, delivery, subtotal - discount + delivery

def main():
    root = tk.Tk()
    root.title("MIS203 Quote Calculator")
    root.geometry("420x280")
    quantity = tk.StringVar(value="1")
    price = tk.StringVar(value="75")
    member = tk.BooleanVar(value=False)
    result = tk.StringVar(value="Enter an order and select Calculate")

    frame = ttk.Frame(root, padding=20)
    frame.pack(fill="both", expand=True)
    ttk.Label(frame, text="Quantity").grid(row=0, column=0, sticky="w", pady=5)
    ttk.Entry(frame, textvariable=quantity).grid(row=0, column=1, pady=5)
    ttk.Label(frame, text="Unit price (TRY)").grid(row=1, column=0, sticky="w", pady=5)
    ttk.Entry(frame, textvariable=price).grid(row=1, column=1, pady=5)
    ttk.Checkbutton(frame, text="Member", variable=member).grid(row=2, column=1, sticky="w")

    def calculate():
        try:
            subtotal, discount, delivery, total = quote(quantity.get(), price.get(), member.get())
        except ValueError as error:
            messagebox.showerror("Invalid order", str(error))
            return
        result.set(f"Subtotal {subtotal:.2f} | Discount {discount:.2f}\n"
                   f"Delivery {delivery:.2f} | Total {total:.2f} TRY")

    ttk.Button(frame, text="Calculate", command=calculate).grid(row=3, column=1, sticky="w", pady=12)
    ttk.Label(frame, textvariable=result, justify="left").grid(row=4, column=0, columnspan=2, sticky="w")
    root.mainloop()

if __name__ == "__main__":
    assert quote("2", "75", False)[-1] == 190
    main()
