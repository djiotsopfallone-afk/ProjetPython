octet = int(input("Entrez un octet IPv4 : "))

if octet < 0:
    print("Octet invalide : valeur inférieure à 0")
elif octet > 255:
    print("Octet invalide : valeur supérieure à 255")
else:
    print("Octet valide")