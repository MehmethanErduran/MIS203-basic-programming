"""Adam Asmaca: tkinter arayüzü.

Dosyalar:
    kelimeler.py -> Kategori ve KelimeBankasi sınıfları (veri)
    oyun.py      -> AdamAsmaca sınıfı (kurallar)
    main.py      -> pencere, çizim ve butonlar (bu dosya)

Çalıştırmak için: python3 main.py
"""
import tkinter as tk

from kelimeler import KelimeBankasi
from oyun import AdamAsmaca, turkce_buyuk

# ---- Renkler ve yazı tipleri ----
ARKA_PLAN = "#1e1b2e"
PANEL = "#2a2640"
TUS = "#3a3555"
TUS_UZERINDE = "#4b4570"
VURGU = "#f5a623"
YAZI = "#f4f1ff"
SOLUK = "#9a93b8"
YESIL = "#3ecf8e"
KIRMIZI = "#ef5b5b"
AHSAP = "#c58b4c"

BASLIK_FONT = ("Helvetica", 26, "bold")
KELIME_FONT = ("Courier", 36, "bold")
NORMAL_FONT = ("Helvetica", 14)
TUS_FONT = ("Helvetica", 16, "bold")

# Türk alfabesi (29 harf), klavyede 3 satır halinde
HARF_SATIRLARI = ["ABCÇDEFGĞH", "IİJKLMNOÖP", "RSŞTUÜVYZ"]
RASTGELE = "Rastgele"


def buton_yap(ebeveyn, yazi, komut, renk=TUS, font=NORMAL_FONT):
    """Renkli bir buton yapar.

    macOS'ta tk.Button arka plan rengini kabul etmez, bu yüzden Label kullanıp
    tıklamayı bind ile yakalıyoruz.
    """
    buton = tk.Label(ebeveyn, text=yazi, bg=renk, fg=YAZI, font=font,
                     padx=12, pady=8, cursor="hand2")
    buton.bind("<Button-1>", lambda olay: komut())
    return buton


class AdamAsmacaPenceresi:
    def __init__(self, root):
        self.root = root
        self.banka = KelimeBankasi()
        self.oyun = None
        self.secili_kategori = RASTGELE
        self.kazanma = 0
        self.kaybetme = 0
        self.harf_tuslari = {}       # "A" -> o harfin Label'ı
        self.kategori_tuslari = {}   # "Spor" -> o kategorinin Label'ı

        self.ekrani_kur()
        self.root.bind("<Key>", self.klavyeden_tahmin)
        self.root.bind("<Return>", lambda olay: self.yeni_oyun())
        self.yeni_oyun()

    # ---------------- Ekranın parçaları ----------------
    def ekrani_kur(self):
        self.root.title("Adam Asmaca")
        self.root.configure(bg=ARKA_PLAN)
        self.root.resizable(False, False)

        # Üst kısım: başlık ve skor
        ust = tk.Frame(self.root, bg=ARKA_PLAN)
        ust.pack(fill="x", padx=30, pady=(20, 10))
        tk.Label(ust, text="ADAM ASMACA", font=BASLIK_FONT,
                 bg=ARKA_PLAN, fg=VURGU).pack(side="left")
        self.skor_yazisi = tk.Label(ust, font=NORMAL_FONT, bg=ARKA_PLAN, fg=SOLUK)
        self.skor_yazisi.pack(side="right")

        # Kategori seçimi
        kategori_satiri = tk.Frame(self.root, bg=ARKA_PLAN)
        kategori_satiri.pack(fill="x", padx=30, pady=(0, 15))
        adlar = [RASTGELE] + self.banka.kategori_adlari()
        for ad in adlar:
            tus = buton_yap(kategori_satiri, ad, lambda a=ad: self.kategori_sec(a),
                            font=("Helvetica", 12))
            tus.pack(side="left", padx=(0, 6))
            self.kategori_tuslari[ad] = tus

        # Orta kısım: solda çizim, sağda kelime bilgisi
        orta = tk.Frame(self.root, bg=ARKA_PLAN)
        orta.pack(fill="x", padx=30)

        self.tuval = tk.Canvas(orta, width=260, height=280, bg=PANEL,
                               highlightthickness=0)
        self.tuval.pack(side="left")

        bilgi = tk.Frame(orta, bg=PANEL, padx=25, pady=25)
        bilgi.pack(side="left", fill="both", expand=True, padx=(15, 0))

        self.kategori_yazisi = tk.Label(bilgi, font=("Helvetica", 13, "bold"),
                                        bg=VURGU, fg=ARKA_PLAN, padx=10, pady=4)
        self.kategori_yazisi.pack(anchor="w")
        self.kelime_yazisi = tk.Label(bilgi, font=KELIME_FONT, bg=PANEL, fg=YAZI)
        self.kelime_yazisi.pack(anchor="w", pady=(35, 25))
        self.hak_yazisi = tk.Label(bilgi, font=("Helvetica", 22), bg=PANEL, fg=KIRMIZI)
        self.hak_yazisi.pack(anchor="w")
        self.mesaj_yazisi = tk.Label(bilgi, font=NORMAL_FONT, bg=PANEL, fg=SOLUK)
        self.mesaj_yazisi.pack(anchor="w", pady=(10, 0))

        # Alt kısım: harf klavyesi
        klavye = tk.Frame(self.root, bg=ARKA_PLAN)
        klavye.pack(pady=(20, 10))
        for satir_harfleri in HARF_SATIRLARI:
            satir = tk.Frame(klavye, bg=ARKA_PLAN)
            satir.pack(pady=3)
            for harf in satir_harfleri:
                tus = buton_yap(satir, harf, lambda h=harf: self.tahmin_yap(h),
                                font=TUS_FONT)
                tus.configure(width=2)
                tus.pack(side="left", padx=3)
                self.harf_tuslari[harf] = tus

        yeni = buton_yap(self.root, "Yeni Oyun  (Enter)", self.yeni_oyun,
                         renk=VURGU, font=("Helvetica", 14, "bold"))
        yeni.configure(fg=ARKA_PLAN)
        yeni.pack(pady=(10, 25))

    def adami_ciz(self):
        c = self.tuval
        c.delete("all")

        # Darağacı her zaman çizilir
        c.create_line(30, 255, 230, 255, fill=AHSAP, width=8, capstyle="round")
        c.create_line(70, 255, 70, 30, fill=AHSAP, width=8, capstyle="round")
        c.create_line(70, 30, 180, 30, fill=AHSAP, width=8, capstyle="round")
        c.create_line(70, 75, 115, 30, fill=AHSAP, width=6)
        c.create_line(180, 30, 180, 65, fill=SOLUK, width=3)

        # Her yanlış tahminde bir parça eklenir
        hata = self.oyun.hata
        if hata >= 1:   # kafa
            c.create_oval(158, 65, 202, 109, outline=YAZI, width=4)
        if hata >= 2:   # gövde
            c.create_line(180, 109, 180, 180, fill=YAZI, width=4)
        if hata >= 3:   # sol kol
            c.create_line(180, 125, 150, 155, fill=YAZI, width=4, capstyle="round")
        if hata >= 4:   # sağ kol
            c.create_line(180, 125, 210, 155, fill=YAZI, width=4, capstyle="round")
        if hata >= 5:   # sol bacak
            c.create_line(180, 180, 155, 225, fill=YAZI, width=4, capstyle="round")
        if hata >= 6:   # sağ bacak
            c.create_line(180, 180, 205, 225, fill=YAZI, width=4, capstyle="round")

        if self.oyun.kaybetti_mi():     # X gözler
            for x in (170, 190):
                c.create_line(x - 4, 80, x + 4, 88, fill=KIRMIZI, width=2)
                c.create_line(x - 4, 88, x + 4, 80, fill=KIRMIZI, width=2)

    def ekrani_guncelle(self):
        self.adami_ciz()
        self.skor_yazisi.configure(
            text=f"Kazanılan: {self.kazanma}    Kaybedilen: {self.kaybetme}")
        self.kategori_yazisi.configure(text=self.oyun.kategori_adi.upper())
        self.kelime_yazisi.configure(text=self.oyun.gorunen_kelime(), fg=YAZI)
        kalan = self.oyun.kalan_hak()
        self.hak_yazisi.configure(text="♥ " * kalan + "♡ " * self.oyun.hata)

        if self.oyun.kazandi_mi():
            self.kelime_yazisi.configure(fg=YESIL)
            self.mesaj_yazisi.configure(text="Tebrikler, kelimeyi buldun!", fg=YESIL)
        elif self.oyun.kaybetti_mi():
            # Kelimenin tamamını göster
            self.kelime_yazisi.configure(text=" ".join(self.oyun.kelime), fg=KIRMIZI)
            self.mesaj_yazisi.configure(text="Kaybettin! Yeni oyun için Enter'a bas.",
                                        fg=KIRMIZI)
        else:
            self.mesaj_yazisi.configure(text=f"Kalan hak: {kalan}", fg=SOLUK)

    # ---------------- Olaylar (tıklama / tuş) ----------------
    def kategori_sec(self, ad):
        self.secili_kategori = ad
        self.yeni_oyun()

    def yeni_oyun(self):
        if self.secili_kategori == RASTGELE:
            kategori = self.banka.rastgele_kategori()
        else:
            kategori = self.banka.kategori_bul(self.secili_kategori)
        self.oyun = AdamAsmaca(kategori.rastgele_kelime(), kategori.ad)

        # Tüm harf tuşlarını eski rengine döndür
        for tus in self.harf_tuslari.values():
            tus.configure(bg=TUS, fg=YAZI)
        # Seçili kategoriyi vurgula
        for ad, tus in self.kategori_tuslari.items():
            if ad == self.secili_kategori:
                tus.configure(bg=VURGU, fg=ARKA_PLAN)
            else:
                tus.configure(bg=TUS, fg=YAZI)
        self.ekrani_guncelle()

    def tahmin_yap(self, harf):
        if self.oyun.bitti_mi():
            return
        sonuc = self.oyun.tahmin_et(harf)
        if sonuc is None:            # bu harf zaten denenmiş
            return
        if sonuc:
            self.harf_tuslari[harf].configure(bg=YESIL, fg=ARKA_PLAN)
        else:
            self.harf_tuslari[harf].configure(bg=PANEL, fg=KIRMIZI)

        if self.oyun.kazandi_mi():
            self.kazanma += 1
        elif self.oyun.kaybetti_mi():
            self.kaybetme += 1
        self.ekrani_guncelle()

    def klavyeden_tahmin(self, olay):
        harf = turkce_buyuk(olay.char)
        if harf in self.harf_tuslari:
            self.tahmin_yap(harf)


def main():
    root = tk.Tk()
    AdamAsmacaPenceresi(root)
    root.mainloop()


if __name__ == "__main__":
    main()
