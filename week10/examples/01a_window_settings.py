import tkinter as tk


def main():
    root = tk.Tk()
    root.title("Window Settings")
    root.geometry("400x250")  # width x height (pixels)
    root.minsize(300, 150)  # cannot be made smaller than this
    root.resizable(True, False)
    # (width, height): only width can change
    root.configure(bg="blue")

    tk.Label(
        root, text="Try resizing this window.", bg="lightyellow", padx=50, pady=50
    ).pack(pady=20)

    tk.Label(root, text="İç boşluk", bg="gold", padx=0, pady=10).pack()

    tk.Label(root, text="Dış boşluk", bg="skyblue").pack(padx=190, pady=15)

    root.mainloop()


if __name__ == "__main__":
    main()
