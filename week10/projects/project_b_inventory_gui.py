"""A small inventory editor with a Tkinter table and stock rules."""
import tkinter as tk
from tkinter import ttk, messagebox

def change_stock(inventory, code, difference):
    if code not in inventory:
        raise ValueError("Unknown product code")
    if difference == 0:
        raise ValueError("Change cannot be zero")
    new_stock = inventory[code]["stock"] + difference
    if new_stock < 0:
        raise ValueError("Insufficient stock")
    inventory[code]["stock"] = new_stock
    return new_stock

def main():
    inventory = {
        "P-101": {"name": "Notebook", "stock": 12},
        "P-102": {"name": "Pen", "stock": 30},
    }
    root = tk.Tk()
    root.title("MIS203 Inventory Desk")
    root.geometry("490x330")
    frame = ttk.Frame(root, padding=18)
    frame.pack(fill="both", expand=True)
    table = ttk.Treeview(frame, columns=("code", "name", "stock"), show="headings", height=7)
    for column, heading in (("code", "Code"), ("name", "Product"), ("stock", "Stock")):
        table.heading(column, text=heading)
    table.pack(fill="both", expand=True)
    code = tk.StringVar(value="P-101")
    amount = tk.StringVar(value="1")

    def refresh():
        for item_id in table.get_children():
            table.delete(item_id)
        for product_code, product in sorted(inventory.items()):
            table.insert("", "end", values=(product_code, product["name"], product["stock"]))

    def apply(sign):
        try:
            value = int(amount.get())
            if value <= 0:
                raise ValueError("Enter a positive quantity")
            change_stock(inventory, code.get().strip().upper(), sign * value)
        except ValueError as error:
            messagebox.showerror("Stock change rejected", str(error))
            return
        refresh()

    controls = ttk.Frame(frame)
    controls.pack(fill="x", pady=12)
    ttk.Entry(controls, textvariable=code, width=12).pack(side="left", padx=4)
    ttk.Entry(controls, textvariable=amount, width=8).pack(side="left", padx=4)
    ttk.Button(controls, text="Receive", command=lambda: apply(1)).pack(side="left", padx=4)
    ttk.Button(controls, text="Sell", command=lambda: apply(-1)).pack(side="left", padx=4)
    refresh()
    root.mainloop()

if __name__ == "__main__":
    main()
