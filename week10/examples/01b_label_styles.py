import tkinter as tk

def main():
    root = tk.Tk()
    
    root.title("Label Styles")
    
    tk.Label(root, text="MIS203", font=("Arial", 28, "bold"), fg="navy").pack(pady=100)
    
    tk.Label(root, text="Basic Programming", font=("Arial", 14, "italic")).pack()
    
    tk.Label(root, text="White on dark green", bg="darkgreen", fg="black", padx=30, pady=5).pack(pady=10)
    
    tk.Label(root, text="Line one\nLine two\nLine three", justify="left").pack()
    
    tk.Label(
        root,
        text="A long sentence is wrapped automatically when it is wider than wraplength.",
        wraplength=200,
    ).pack(padx=20, pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
