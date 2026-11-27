ip1 = int(input("Dernier octet de la première IP : "))
ip2 = int(input("Dernier octet de la deuxième IP : "))

if ip1 < 0 or ip1 > 255 or ip2 < 0 or ip2 > 255:
    print("Adresse IP invalide")
else:
    bloc1 = (ip1 // 64) * 64
    bloc2 = (ip2 // 64) * 64

    print(f"Première adresse : 192.168.10." + str(ip1))
    print("Deuxième adresse : 192.168.10." + str(ip2))

    print(f"Sous-réseau 1 : 192.168.10." + str(bloc1))
    print(f"Sous-réseau 2 : 192.168.10." + str(bloc2))

    if bloc1 == bloc2:
        print(f"Les deux appareils appartiennent au même sous-réseau")
    else:
        print(f"Les deux appareils appartiennent à des sous-réseaux différents")