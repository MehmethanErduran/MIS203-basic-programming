inventory = {
    "P-101": {"name": "Notebook", 
              "price": 75.0, 
              "stock": 12},
    
    "P-102": {"name": "Pen", 
              "price": 20.0, 
              "stock": 30},
            }

for code, item in inventory.items():
    print(f"{code}: {item['name']} ({item['stock']} units)")


for pair in inventory.items():
    code = pair[0]   # anahtar → "P-101"
    item = pair[1]   # değer   → {"name": "Notebook", ...}
    print(f"{code}: {item['name']} ({item['stock']} units)")


for pair in inventory.items():
    print(f"{pair[0]}: {pair[1]['name']} ({pair[1]['stock']} units)")
    
    
    
    
    
    
    # İç içe sözlük yapısı
ders_kayitlari = {
    "YBS311": {
        "ad": "İnsan-Bilgisayar Etkileşimi",
        "ogrenciler": ["Ali", "Zeynep", "Mert"]
    },
    "YBS411": {
        "ad": "Yapay Zeka",
        "ogrenciler": ["Can", "Elif"]
    }
}

# İç içe erişim
print(ders_kayitlari["YBS311"]["ogrenciler"][0])  # Ali

# Dictionary Comprehension: Tek satırda yeni sözlük üretme
sayilar = [1, 2, 3, 4, 5]
kareler = {x: x**2 for x in sayilar}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Koşullu Dictionary Comprehension (Sadece 70 ve üzeri alanları filtrele)
sinav_notlari = {"Ali": 65, "Ayşe": 88, "Mehmet": 72, "Deniz": 54}
gecenler = {isim: puan for isim, puan in sinav_notlari.items() if puan >= 70}
# {'Ayşe': 88, 'Mehmet': 72}
