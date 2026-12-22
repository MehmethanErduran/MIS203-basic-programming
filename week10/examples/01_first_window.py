import tkinter as tk

def main():
    root = tk.Tk()      # width x height (pixels)
    root.title("MIS203 First Window")
    tk.Label(root, text="Hello, MIS203!", padx=240, pady=24).pack()
    root.mainloop()
    
if __name__ == "__main__":
    main()
