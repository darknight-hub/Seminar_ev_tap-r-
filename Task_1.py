adlar = ['Arif','Kenan','Ali','Tural']

while True:
    s = input("""
1. Əlavə et
2. Dəyiş
3. Sil
4. Göstər
Seçim: """)

    if s == "1":
        adlar.append(input("Ad: "))

    elif s == "2":
        k = input("Köhnə: ")
        yeni = input("Yeni: ")
        if k in adlar:
            adlar.remove(k)
            adlar.append(yeni)

    elif s == "3":
        a = input("Sil: ")
        if a in adlar:
            adlar.remove(a)

    elif s == "4":
        print(adlar if adlar else "Boş")

    else:
        print("Yanlış seçim!")
