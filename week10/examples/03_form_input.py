import tkinter as tk
from tkinter import ttk

def main():
    root = tk.Tk()
    style = ttk.Style()
    style.theme_use("aqua")
    
    name = tk.StringVar()
    result = tk.StringVar()
    
    ttk.Entry(root, textvariable=name).pack(padx=20, pady=8)
    ttk.Button(root, text="Greet", command=lambda: result.set(f"Hello, {name.get()}!")).pack()
    ttk.Label(root, textvariable=result).pack(pady=8)
    root.mainloop()
    
if __name__ == "__main__":
    main()
