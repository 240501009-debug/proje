import random
import os
import json

MAX_HATA = 6
TOL = 1e-6
SKOR_DOSYASI = "odev_list.json"

kelime_listesi = {
    "meyve": ["avokado", "erik", "ahududu", "böğürtlen"],
    "hayvan": ["tavşan", "ördek", "maymun", "fil"],
    "teknoloji": ["bilgisayar", "kulaklık", "telefon"]
}

adam_cizgileri = [
    """
     ________
    |/      |
    |      
    |      
    |       
    |      
    |
    =========
    """,
    """
     ________
    |/      |
    |      (_)
    |      
    |       
    |      
    |
    =========
    """,
    """
     ________
    |/      |
    |      (_)
    |       |
    |       |
    |      
    |
    =========
    """,
    """
     ________
    |/      |
    |      (_)
    |      -|
    |       |
    |      
    |
    =========
    """,
    """
     ________
    |/      |
    |      (_)
    |      -|-
    |       |
    |      
    |
    =========
    """,
    """
     ________
    |/      |
    |      (_)
    |      -|-
    |      -|
    |      
    |
    =========
    """,
    """
     ________
    |/      |
    |      (_)
    |      -|-
    |      -|-
    |      
    |
    =========
    """
]


def temizle():
    os.system("cls" if os.name == "nt" else "clear")


def rastgele_kelime():
    kategori = random.choice(list(kelime_listesi.keys()))
    kelime = random.choice(kelime_listesi[kategori])
    return kategori, kelime


def kelime_goster(kelime, dogru_harfler):
    gosterim = ""
    for h in kelime:
        if h in dogru_harfler:
            gosterim += h + " "
        else:
            gosterim += "_ "
    return gosterim.strip()


def adam_ciz(hata):
    print(adam_cizgileri[hata])


def skorlari_yukle():
    try:
        with open(SKOR_DOSYASI, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def skor_kaydet(isim, puan):
    skorlar = skorlari_yukle()
    skorlar.append({"isim": isim, "puan": puan})
    with open(SKOR_DOSYASI, 'w', encoding='utf-8') as f:
        json.dump(skorlar, f, ensure_ascii=False, indent=2)


def skor_tablosu_goster(isim, puan):
    skorlar = skorlari_yukle()
    skorlar.sort(key=lambda x: x['puan'], reverse=True)

    print("\n" + "=" * 50)
    print(" SKOR TABLOSU ".center(50))
    print("=" * 50)

    for i, skor in enumerate(skorlar[:5], 1):
        if skor['isim'] == isim and skor['puan'] == puan:
            print(f"-> {i}. {skor['isim']}: {skor['puan']} puan ")
        else:
            print(f"   {i}. {skor['isim']}: {skor['puan']} puan")

    print("=" * 50)

    oyuncu_sirasi = None
    for i, skor in enumerate(skorlar, 1):
        if skor['isim'] == isim and skor['puan'] == puan:
            oyuncu_sirasi = i
            break

    if oyuncu_sirasi and oyuncu_sirasi <= 5:
        print(f"\nTebrikler! İlk 5'te bitirdiniz! (Sıra: {oyuncu_sirasi})")
    elif oyuncu_sirasi:
        print(f"\n {oyuncu_sirasi}. sırada bitirdiniz!")
    print()


def oyun():
    temizle()
    print("=== ADAM ASMACA OYUNUNA HOŞGELDİNİZ! ===\n")
    isim = input("Oyuncu isminiz: ") or "Anonim"

    kategori, kelime = rastgele_kelime()
    dogru_harfler = set()
    tahminler = set()
    yanlis_harfler = set()
    kullanilan_islemler = set()
    hata = 0
    puan = 0
    bonus = 0


    while hata < MAX_HATA:
        temizle()
        print(f" Oyuncu: {isim}")
        print(f" Puan: {puan}")
        print(f" Bonus: {bonus}")
        print(f" Kalan Hak: {MAX_HATA - hata}")
        yanlis_str = ', '.join(sorted(yanlis_harfler)) if yanlis_harfler else '-'
        print(f" Yanlış Harfler: {yanlis_str}")
        print(f" Kullanılan İşlemler: {', '.join(kullanilan_islemler) or '-'}\n")

        adam_ciz(hata)

        print("\nKelime:", kelime_goster(kelime, dogru_harfler))
        print("\nSeçenekler:\n1- Harf tahmini\n2- İşlem çözme\n3- İpucu al\nq- Çıkış")

        secim = input("Seçiminiz: ").lower()

        if secim == "1":
            temizle()
            print("=== Harf Tahmini ===")

            print(f" Puan: {puan}")
            print(f" Bonus: {bonus}")
            print(f" Kalan Hak: {MAX_HATA - hata}")
            yanlis_str = ', '.join(sorted(yanlis_harfler)) if yanlis_harfler else '-'
            print(f" Yanlış Harfler: {yanlis_str}\n")
            adam_ciz(hata)
            harf = input("Bir harf girin: ").lower()
            if len(harf) != 1 or not harf.isalpha():
                print("Geçersiz giriş.")
                input("Devam için Enter...")
                continue
            if harf in tahminler:
                print("Bu harfi zaten denediniz.")
                input("Devam için Enter...")
                continue
            tahminler.add(harf)
            if harf in kelime:
                dogru_harfler.add(harf)
                puan += 10
                print("Doğru tahmin! +10 puan.")
            else:
                yanlis_harfler.add(harf)
                hata += 1
                puan -= 5
                print("Yanlış tahmin! -5 puan ve +1 hata.")
            input("Devam için Enter...")


        elif secim == "2":
            temizle()
            print("=== İşlem Çözme ===")
            adam_ciz(hata)
            islemler = {"1": "toplama", "2": "çıkarma", "3": "çarpma", "4": "bölme"}
            print("\nİşlemler:")
            for k, v in islemler.items():
                durum = "(kullanıldı)" if v in kullanilan_islemler else ""
                print(f"{k}- {v} {durum}")

            sec = input("İşlem seçin (1-4 veya iptal): ")
            if sec == "iptal":
                continue
            if sec not in islemler:
                print("Geçersiz seçim.")
                input("Devam için Enter...")
                continue

            islem_adi = islemler[sec]
            if islem_adi in kullanilan_islemler:
                print("Bu işlem zaten kullanıldı.")
                input("Devam için Enter...")
                continue

            try:
                a = float(input("Birinci sayı: "))
                b = float(input("İkinci sayı: "))
            except ValueError:
                print("Geçersiz sayı.")
                input("Devam için Enter...")
                continue

            if islem_adi == "bölme" and abs(b) <= TOL:
                print("Bölen sıfır olamaz! Hata artar.")
                hata += 1
                input("Devam için Enter...")
                continue

            sonuc = {"toplama": a + b, "çıkarma": a - b, "çarpma": a * b, "bölme": a / b}[islem_adi]
            try:
                cevap = float(input(f"{a} {islem_adi} {b} = ? "))
            except ValueError:
                print("Geçersiz cevap. İşlem yanlış sayıldı.")
                hata += 1
                puan -= 10
                kullanilan_islemler.add(islem_adi)
                input("Devam için Enter...")
                continue

            if abs(cevap - sonuc) <= TOL:
                puan += 15
                bonus += 1
                kullanilan_islemler.add(islem_adi)
                print("Doğru işlem! +15 puan ve +1 bonus.")
                kalan = [h for h in kelime if h not in dogru_harfler]
                if kalan:
                    yeni = random.choice(kalan)
                    dogru_harfler.add(yeni)
                    print(f"Bonusla '{yeni}' harfi açıldı!")
            else:
                hata += 1
                puan -= 10
                kullanilan_islemler.add(islem_adi)
                print(f"Yanlış işlem! Beklenen sonuç {sonuc}. -10 puan.")
            input("Devam için Enter...")


        elif secim == "3":
            temizle()
            print("=== İpucu ===")
            adam_ciz(hata)
            if bonus > 0:
                bonus -= 1
                print(f"İpucu: Kelime kategorisi = {kategori}")
            else:
                print("Yeterli bonus yok.")
            input("Devam için Enter...")


        elif secim == "q":
            print("Oyundan çıkıldı.")
            return

        if all(h in dogru_harfler for h in kelime):
            puan += 50
            print(f"Tebrikler! Kelime: {kelime}")
            print(f"Final bonusu: +50 puan")
            break

    if hata >= MAX_HATA:
        temizle()
        adam_ciz(hata)
        puan -= 20
        print(f"Üzgünüm, hata hakkınız bitti. Kelime: {kelime}")
        print("Final cezası: -20 puan")

    print(f"\nOyun bitti! Toplam puanınız: {puan}")

    skor_kaydet(isim, puan)
    skor_tablosu_goster(isim, puan)


oyun()
