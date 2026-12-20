import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Frames")
    root.geometry("400x250")

    header = tk.Frame(root, bg="navy")
    header.pack(fill="x")
    tk.Label(header, text="Header", bg="navy", fg="white", font=("Arial", 16)).pack(pady=8)

    body = tk.Frame(root)
    body.pack(fill="both", expand=True)
    tk.Label(body, text="Left", bg="lightblue", width=12).pack(side="left", fill="y")
    tk.Label(body, text="Main content").pack(expand=True)

    footer = tk.Frame(root, bg="gray80")
    footer.pack(fill="x")
    tk.Label(footer, text="Footer", bg="gray80").pack(pady=4)
    root.mainloop()

if __name__ == "__main__":
    main()
