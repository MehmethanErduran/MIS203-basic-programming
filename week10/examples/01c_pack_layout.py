import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Pack Layout")
    root.geometry("400x300")
    tk.Label(root, text="TOP (fill x)", bg="tomato", pady=5).pack(side="top", fill="x")
    tk.Label(root, text="BOTTOM", bg="gold").pack(side="bottom", fill="x")
    tk.Label(root, text="LEFT (fill y)", bg="skyblue", padx=100).pack(side="left", fill="y")
    tk.Label(root, text="RIGHT", bg="plum").pack(side="right")
    tk.Label(root, text="Fills the rest", bg="lightgreen").pack(fill="both", expand=True)
    root.mainloop()

if __name__ == "__main__":
    main()
