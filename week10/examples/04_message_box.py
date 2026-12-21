import tkinter as tk
from tkinter import messagebox, ttk

def main():
    root = tk.Tk()
    root.title("Confirmation")
    ttk.Button(root, text="Save", command=lambda: messagebox.showinfo("Saved", "Record saved.")).pack(padx=25, pady=25)
    root.mainloop()
    
if __name__ == "__main__":
    main()
