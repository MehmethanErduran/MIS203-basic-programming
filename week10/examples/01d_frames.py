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
    
    
    

# import tkinter.font as tkfont

# root = tk.Tk()
# label = tk.Label(root, text="Left", width=12)
# font = tkfont.nametofont(label.cget("font"))   # etiketin kullandığı yazı tipi

# print(font.measure("0"))              # 9   → tek bir "0" kaç piksel
# print(font.measure("0" * 12))         # 98  → 12 tane "0" kaç piksel
# print(font.measure("1"))              # 6
# print(label.winfo_reqwidth())         # 114 → etiketin istediği toplam genişlik



# Ad	Çözünürlük	Toplam piksel
# HD	1280 × 720	~0,9 milyon
# FHD	1920 × 1080	~2,1 milyon
# QHD (2K)	2560 × 1440	~3,7 milyon
# 4K (UHD)	3840 × 2160	~8,3 milyon