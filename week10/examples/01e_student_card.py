import tkinter as tk

def main():
    student = {
        "name": "Ayse Yilmaz", 
        "id": "2024001", 
        "department": "MIS", 
        "year": 2
        }

    root = tk.Tk()
    root.title("Student Card")
    root.resizable(False, False)

    card = tk.Frame(root, bg="white", padx=20, pady=15, relief="raised", borderwidth=5)
    card.pack(padx=10, pady=10)
    
    tk.Label(card, text="STUDENT CARD", 
             bg="white", fg="darkred", font=("Arial", 14, "bold")).pack()
    
    for key, value in student.items():
        tk.Label(card, 
                 text=f"{key}: {value}", 
                 bg="white", 
                 fg="black", 
                 anchor="w").pack(fill="x")
    root.mainloop()

if __name__ == "__main__":
    main()
    
# relief:Kenarlığın stilidir.
# Seçenekler flat, raised, sunken, groove, ridge, solid
