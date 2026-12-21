"""Kategoriler ve kelimeler: oyunun "veri" kısmı burada durur."""
import random


class Kategori:
    """Bir kategori: bir adı ve bir kelime listesi vardır."""

    def __init__(self, ad, kelimeler):
        self.ad = ad
        self.kelimeler = kelimeler

    def rastgele_kelime(self):
        return random.choice(self.kelimeler)

    def __str__(self):
        return f"{self.ad} ({len(self.kelimeler)} kelime)"


class KelimeBankasi:
    """Tüm kategorileri bir arada tutan sınıf.

    Kelimeler BÜYÜK harfle yazılır (İ ve I farkına dikkat!).
    Yeni kategori eklemek için listeye bir Kategori(...) satırı eklemek yeterli.
    """

    def __init__(self):
        self.kategoriler = [
            Kategori("Hayvanlar", [
                "ASLAN", "KAPLAN", "ZÜRAFA", "PENGUEN", "KELEBEK", "TİMSAH",
                "KAPLUMBAĞA", "SİNCAP", "YUNUS", "BAYKUŞ", "ÖRDEK", "KİRPİ",
            ]),
            Kategori("Meyve & Sebze", [
                "KARPUZ", "ÇİLEK", "PORTAKAL", "ÜZÜM", "ARMUT", "KİRAZ",
                "PATLICAN", "ISPANAK", "BROKOLİ", "MANDALİNA", "ŞEFTALİ", "BEZELYE",
            ]),
            Kategori("Şehirler", [
                "İSTANBUL", "ANKARA", "İZMİR", "TRABZON", "ESKİŞEHİR", "ERZURUM",
                "GAZİANTEP", "ÇANAKKALE", "MUĞLA", "DİYARBAKIR", "NEVŞEHİR", "KONYA",
            ]),
            Kategori("Meslekler", [
                "ÖĞRETMEN", "DOKTOR", "MÜHENDİS", "AVUKAT", "HEMŞİRE", "MİMAR",
                "AŞÇI", "PİLOT", "ECZACI", "BERBER", "MUHASEBECİ", "YAZILIMCI",
            ]),
            Kategori("Spor", [
                "FUTBOL", "BASKETBOL", "VOLEYBOL", "YÜZME", "GÜREŞ", "TENİS",
                "OKÇULUK", "KAYAK", "BOKS", "HENTBOL", "SATRANÇ", "BİSİKLET",
            ]),
            Kategori("Programlama", [
                "DEĞİŞKEN", "DÖNGÜ", "FONKSİYON", "SÖZLÜK", "LİSTE", "ALGORİTMA",
                "SINIF", "NESNE", "KLAVYE", "BİLGİSAYAR", "VERİTABANI", "KOŞUL",
            ]),
        ]

    def kategori_adlari(self):
        adlar = []
        for kategori in self.kategoriler:
            adlar.append(kategori.ad)
        return adlar

    def kategori_bul(self, ad):
        for kategori in self.kategoriler:
            if kategori.ad == ad:
                return kategori
        return None

    def rastgele_kategori(self):
        return random.choice(self.kategoriler)


if __name__ == "__main__":
    ALFABE = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
    banka = KelimeBankasi()
    for kategori in banka.kategoriler:
        print(kategori)
        for kelime in kategori.kelimeler:
            for harf in kelime:
                assert harf in ALFABE, f"{kelime} içinde geçersiz harf: {harf}"
    assert banka.kategori_bul("Spor").ad == "Spor"
    assert banka.kategori_bul("Yok") is None
    print("kelimeler.py testleri geçti")
