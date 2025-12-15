print("Şifre Kontrol Programı")

dogru_sifre = "python123"
for hak in range(3):
    giris: str = input("Şifrenizi Giriniz: ")

    if giris == dogru_sifre:
       print("Giriş Başarlı ✅")
       break
    else:
       print("Hatalı şifre ❌" )
else:
   print("3 kez hatalı giriş.Erişimizniz engellendi 🚫")