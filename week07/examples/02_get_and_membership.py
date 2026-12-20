stock = {"P-101": 12, 
         "P-102": 0}

code = input("Product code: ").strip().upper()

if code in stock:
    print("Stock:", stock[code])
else:
    print("Unknown code")




ders_kredileri = {
    "YBS101": 4, 
    "YBS203": 3, 
    "YBS305": 5
    }
# Sadece anahtarlar üzerinde dönme (varsayılan davranış)
for kod in ders_kredileri:
    print(kod)
# Sadece değerler üzerinde dönme
for kredi in ders_kredileri.values():
    print(kredi)
# Hem anahtar hem değer üzerinde dönme (En temiz ve yaygın kullanım)
for kod, kredi in ders_kredileri.items():
    print(f"{kod} dersinin kredisi: {kredi}")

# Dinamik görünüm (View) davranışı
anahtarlar = ders_kredileri.keys()
ders_kredileri["YBS401"] = 4
print(anahtarlar)  # dict_keys(['YBS101', 'YBS203', 'YBS305', 'YBS401']) -> Otomatik güncellendi!