bakiye = 5000

while True:
    print("\n1- Bakiye Görüntüle")
    print("2- Para Yatır")
    print("3- Para Çek")
    print("4- Çıkış")

    secim = input("İşlem seçiniz: ")

    if secim == "1":
        print("Bakiyeniz:", bakiye, "TL")

    elif secim == "2":
        miktar = float(input("Yatırılacak miktar: "))

        if miktar > 0:
            bakiye += miktar
            print("Para yatırıldı.")
        else:
            print("Geçersiz miktar!")

    elif secim == "3":
        miktar = float(input("Çekilecek miktar: "))

        if miktar <= 0:
            print("Geçersiz miktar!")
        elif miktar <= bakiye:
            bakiye -= miktar
            print("Para çekildi.")
        else:
            print("Yetersiz bakiye!")

    elif secim == "4":
        print("İyi günler!")
        break

    else:
        print("Geçersiz işlem seçtiniz.")
