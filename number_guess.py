import random

tutulan_sayi = random.randint(1,100)

hak = 5

print("Sayı Tahmin Oyunu")
print("1-100 arasında bir sayı tuttum.")
print("5 tahmin hakkın var")

while hak > 0:
    tahmin =int(input("Tahminin: "))

    if tahmin == tutulan_sayi:
        print("Kazandın")
        break
    elif tahmin < tutulan_sayi:
        print("Daha büyük ")
    else:
        print("Daha küçük ")

    hak -= 1
    print("Kalan hak: " , hak)

else:
    print("Hakkın bitti ")
    print("Sayı:" , tutulan_sayi)
