# from pathlib import Path

# source = Path(__file__).resolve().parents[1] / "data" / "feedback.txt"

# text = source.read_text(encoding="utf-8")

# print(text)
# print("Lines:", len(text.splitlines()))




class Ogrenci:
    def __init__(self, ad, soyad, notlar):   # nesne oluşturulurken çalışır #initializer
        self.ad = ad                  # özellik
        self.soyad = soyad            # özellik
        self.notlar = notlar          # özellik

    def ortalama(self):               # metod
        return sum(self.notlar) / len(self.notlar)

ali = Ogrenci("Ali", "Yılmaz", [80, 90, 70])    # nesne oluştur
ayse = Ogrenci("Ayşe", "Demir", [95, 85])

print(ali.ad, ali.soyad, ali.ortalama())         # Ali Yılmaz 80.0
print(ayse.ad, ayse.soyad, ayse.ortalama())       # Ayşe Demir 90.0

# ----

# hesap1_sahip = "Ali"
# hesap1_bakiye = 1000

# hesap2_sahip = "Ayşe"
# hesap2_bakiye = 500

# def para_yatir(bakiye, miktar):
#     return bakiye + miktar

# def para_cek(bakiye, miktar):
#     if miktar > bakiye:
#         print("Yetersiz bakiye")
#         return bakiye
#     return bakiye - miktar

# hesap1_bakiye = para_yatir(hesap1_bakiye, 200)
# hesap2_bakiye = para_cek(hesap2_bakiye, 100)

# ----

# class BankaHesabi:
#     def __init__(self, sahip, bakiye=0):
#         self.sahip = sahip
#         self.bakiye = bakiye

#     def para_yatir(self, miktar):
#         self.bakiye += miktar

#     def para_cek(self, miktar):
#         if miktar > self.bakiye:
#             print("Yetersiz bakiye")
#         else:
#             self.bakiye -= miktar

# ali = BankaHesabi("Ali", 1000)
# ayse = BankaHesabi("Ayşe", 500)

# ali.para_yatir(200)
# ayse.para_cek(100)
# print(ali.bakiye)   # 1200