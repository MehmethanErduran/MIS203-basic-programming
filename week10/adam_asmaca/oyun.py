"""Oyunun kuralları. Bu dosya ekranla (tkinter) hiç ilgilenmez, bu yüzden kolayca test edilir."""


def turkce_buyuk(harf):
    """Python'da "i".upper() sonucu "I" olur; Türkçe için "İ" olmalı."""
    if harf == "i":
        return "İ"
    if harf == "ı":
        return "I"
    return harf.upper()


class AdamAsmaca:
    def __init__(self, kelime, kategori_adi, max_hata=6):
        self.kelime = kelime
        self.kategori_adi = kategori_adi
        self.max_hata = max_hata
        self.tahminler = []        # denenen tüm harfler
        self.hata = 0              # yanlış tahmin sayısı

    def tahmin_et(self, harf):
        """Harf kelimede varsa True, yoksa False döndürür. Daha önce denendiyse None."""
        if harf in self.tahminler:
            return None
        self.tahminler.append(harf)
        if harf in self.kelime:
            return True
        self.hata += 1
        return False

    def gorunen_kelime(self):
        """Bulunan harfleri gösterir, bulunmayanların yerine _ koyar. Örnek: "K _ _ İ _ İ" """
        sonuc = ""
        for harf in self.kelime:
            if harf in self.tahminler:
                sonuc += harf + " "
            else:
                sonuc += "_ "
        return sonuc.strip()

    def kalan_hak(self):
        return self.max_hata - self.hata

    def kazandi_mi(self):
        for harf in self.kelime:
            if harf not in self.tahminler:
                return False
        return True

    def kaybetti_mi(self):
        return self.hata >= self.max_hata

    def bitti_mi(self):
        return self.kazandi_mi() or self.kaybetti_mi()


if __name__ == "__main__":
    assert turkce_buyuk("i") == "İ"
    assert turkce_buyuk("ş") == "Ş"

    oyun = AdamAsmaca("KİRPİ", "Hayvanlar")
    assert oyun.gorunen_kelime() == "_ _ _ _ _"
    assert oyun.tahmin_et("İ") is True
    assert oyun.gorunen_kelime() == "_ İ _ _ İ"
    assert oyun.tahmin_et("İ") is None          # aynı harf ikinci kez sayılmaz
    assert oyun.tahmin_et("A") is False
    assert oyun.kalan_hak() == 5
    for harf in "KRP":
        oyun.tahmin_et(harf)
    assert oyun.kazandi_mi() and oyun.bitti_mi()

    oyun = AdamAsmaca("MUZ", "Meyve", max_hata=2)
    oyun.tahmin_et("A")
    oyun.tahmin_et("E")
    assert oyun.kaybetti_mi()
    print("oyun.py testleri geçti")
