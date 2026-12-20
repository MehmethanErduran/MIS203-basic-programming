import tkinter as tk

def main():
    student = {"name": "Ayse Yilmaz", "id": "2024001", "department": "MIS", "year": 2}

    root = tk.Tk()
    root.title("Student Card")
    root.resizable(False, False)

    card = tk.Frame(root, bg="white", padx=20, pady=15, relief="ridge", borderwidth=3)
    card.pack(padx=20, pady=20)
    tk.Label(card, text="STUDENT CARD", bg="white", fg="darkred", font=("Arial", 14, "bold")).pack()
    for key, value in student.items():
        tk.Label(card, text=f"{key.title()}: {value}", bg="white", anchor="w").pack(fill="x")
    root.mainloop()

if __name__ == "__main__":
    main()
