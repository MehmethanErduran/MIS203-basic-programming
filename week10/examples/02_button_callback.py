import tkinter as tk

def main():
    root = tk.Tk()
    message = tk.StringVar(value="Select the button")
    tk.Label(root, textvariable=message).pack(padx=20, pady=10)
    tk.Button(root, text="Select", command=lambda: message.set("Selected!")).pack(pady=10)
    root.mainloop()
    
    def on_click():
        message.set("Selected!")
    
if __name__ == "__main__":
    main()
