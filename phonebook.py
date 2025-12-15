rehber = {}
while True:
    print("\n---Telefon Rehberi---")
    print("1-Kişi Ekle")
    print("2-Kişi Ara")
    print("3-Çıkış")

    secim = input("Seçimin: ")

    if secim == "1":
        isim = input("İsim: ")
        numara =input("Numara: ")
        rehber[isim] = numara
        print("Kişi eklendi ")

    elif secim == "2":
        isim = input("Aranan isim: ")
        if isim in rehber:
            print("Numara:",rehber[isim])
        else:
            print("Kişi bulunamadı: ")
    
    elif secim == "3":
        print("Çıkılıyor ")
        break
    else:
        print("Geçersiz seçim ")