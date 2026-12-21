import tkinter as tk
from tkinter import ttk
def main():
    root = tk.Tk()
    table = ttk.Treeview(root, columns=("name", "stock"), show="headings")
    table.heading("name", text="Product")
    table.heading("stock", text="Stock")
    table.insert("", "end", values=("Notebook", 12))
    table.pack(padx=20, pady=20)
    root.mainloop()
if __name__ == "__main__":
    main()
