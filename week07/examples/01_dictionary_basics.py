# product = {"code": "P-101", 
#            "name": "Notebook", 
#            "price": 75.0}

# print(product["name"])

# product["stock"] = 12


# product["price"] = 80.0
# print(product)






# # 1. Süslü parantez ile tanımlama (en yaygın yöntem)
# ogrenci = {
#     "ad": "Ayşe",
#     "numara": 2026104,
#     "bolum": "YBS",
#     "ortalama": 3.45
# }

# ayarlar = {
#     "tema": "koyu",
#     "dil": "tr",
#     "bildirim": True
# }

# # 2. dict() kurucusu ile tanımlama
# ayarlar = dict(tema="koyu", dil="tr", bildirim=True)

# # 3. İkili (key, value) demetlerinden oluşan listeden üretme
# not_listesi = [("Matematik", 85), ("Algoritma", 92)]

# notlar = dict(not_listesi)

# print(notlar)




stok = {"kalem": 50, "defter": 20}

# Erişim
print(stok["kalem"])       

print(stok["silgi"])    


print(stok.get("silgi"))    
     
print(stok.get("silgi", 0))

# Ekleme ve Güncelleme
stok["silgi"] = 35                   # "silgi" yoksa ekler
stok["kalem"] = 45                   # "kalem" varsa değerini günceller
stok.update({"cetvel": 10, "defter": 25})  # Toplu ekleme/güncelleme

# Silme Yöntemleri
silinen_adet = stok.pop("cetvel")          # Anahtarı siler ve değerini döndürür
guvenli_sil = stok.pop("olmayan", None)    # Yoksa hata vermez, None döndürür
del stok["dosya"]                          # Anahtarı doğrudan siler
son_eklenen = stok.popitem()               # Son eklenen (key, value) çiftini siler ve döndürür
stok.clear()                               # Sözlüğün içini tamamen boşaltır