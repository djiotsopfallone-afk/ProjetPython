postes = int(input("Nombre de postes connectés : "))

if postes <= 0:
    print("Nombre invalide")
elif postes <= 5:
    print("Forfait conseillé : 50 Mb/s")
elif postes <= 15:
    print("Forfait conseillé : 150 Mb/s")
elif postes <= 30:
    print("Forfait conseillé : 300 Mb/s")
else:
    print("Forfait conseillé : 500 Mb/s")