# Harf Notu Hesaplama Uygulaması

ogrenciler = []


# Not alma ve doğrulama fonksiyonu
def not_al(mesaj):

    while True:
        try:
            not_degeri = int(input(mesaj))

            if 0 <= not_degeri <= 100:
                return not_degeri

            else:
                print("Not 0-100 arasında olmalıdır.")

        except ValueError:
            print("Lütfen sayı giriniz.")



# Öğrenci ekleme fonksiyonu
def ogrenci_ekle():

    isim = input("Öğrenci adı: ")

    while isim.strip() == "":
        print("İsim boş bırakılamaz.")
        isim = input("Öğrenci adı: ")


    vize = not_al("Vize notu: ")
    final = not_al("Final notu: ")


    ogrenci = {
        "isim": isim,
        "vize": vize,
        "final": final
    }


    ogrenciler.append(ogrenci)

    print("Öğrenci başarıyla eklendi.")



# Ortalama hesaplama
def ortalama_hesapla(vize, final):

    ortalama = (vize * 0.40) + (final * 0.60)

    return ortalama



    # Harf notu hesaplama
def harf_notu_hesapla(ortalama):

    if ortalama >= 90:
        return "AA"

    elif ortalama >= 85:
        return "BA"

    elif ortalama >= 80:
        return "BB"

    elif ortalama >= 75:
        return "CB"

    elif ortalama >= 65:
        return "CC"

    elif ortalama >= 50:
        return "DC"

    elif ortalama >= 40:
        return "DD"

    else:
        return "FF"

def ogrencileri_listele():
def dosyaya_kaydet():

    dosya = open("notlar.txt", "w", encoding="utf-8")


    for ogrenci in ogrenciler:

        ortalama = ortalama_hesapla(
            ogrenci["vize"],
            ogrenci["final"]
        )

        harf = harf_notu_hesapla(ortalama)


        dosya.write("---------------------\n")
        dosya.write("Ad: " + ogrenci["isim"] + "\n")
        dosya.write("Vize: " + str(ogrenci["vize"]) + "\n")
        dosya.write("Final: " + str(ogrenci["final"]) + "\n")
        dosya.write("Ortalama: " + str(round(ortalama, 2)) + "\n")
        dosya.write("Harf Notu: " + harf + "\n")


    dosya.close()

    print("Sonuçlar notlar.txt dosyasına kaydedildi.")
    
    if len(ogrenciler) == 0:

        print("Henüz öğrenci bulunmamaktadır.")
        return


    print("\n===== ÖĞRENCİ LİSTESİ =====")


    for ogrenci in ogrenciler:

        ortalama = ortalama_hesapla(
            ogrenci["vize"],
            ogrenci["final"]
        )

        harf = harf_notu_hesapla(ortalama)


        print("---------------------")
        print("Ad:", ogrenci["isim"])
        print("Vize:", ogrenci["vize"])
        print("Final:", ogrenci["final"])
        print("Ortalama:", round(ortalama, 2))
        print("Harf Notu:", harf)

# Öğrencileri listeleme
def dosyaya_kaydet():

    dosya = open("notlar.txt", "w", encoding="utf-8")


    for ogrenci in ogrenciler:

        ortalama = ortalama_hesapla(
            ogrenci["vize"],
            ogrenci["final"]
        )

        harf = harf_notu_hesapla(ortalama)


        dosya.write("---------------------\n")
        dosya.write("Ad: " + ogrenci["isim"] + "\n")
        dosya.write("Vize: " + str(ogrenci["vize"]) + "\n")
        dosya.write("Final: " + str(ogrenci["final"]) + "\n")
        dosya.write("Ortalama: " + str(round(ortalama, 2)) + "\n")
        dosya.write("Harf Notu: " + harf + "\n")


    dosya.close()

    print("Sonuçlar notlar.txt dosyasına kaydedildi.")


# Menü fonksiyonu
def menu():

    print("\n===== HARF NOTU HESAPLAMA =====")
    print("1 - Öğrenci Ekle")
    print("2 - Öğrencileri Listele")
    print("3 - Harf Notlarını Hesapla")
    print("4 - Sonuçları Dosyaya Kaydet")
    print("5 - Çıkış")



# Ana program

# Ana program

while True:

    menu()

    secim = input("Seçiminiz: ")


    if secim == "1":

        ogrenci_ekle()


    elif secim == "2":

        ogrencileri_listele()


    elif secim == "3":

        ogrencileri_listele()


    elif secim == "4":

        dosyaya_kaydet()


    elif secim == "5":

        print("Program kapatıldı.")
        break


    else:

        print("Hatalı seçim yaptınız.")