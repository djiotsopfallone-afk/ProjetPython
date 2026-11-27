ip = str(input("Adresse IP : "))
passerelle = str(input("Passerelle : "))
dns = str(input("Serveur DNS : "))

if ip.strip() != "" and passerelle.strip() != "" and dns.strip() != "":
    print("Configuration complète")
else:
    print("Configuration incomplète")

    if ip.strip() == "":
        print(f"IP : manquante")
    else:
        print(f"IP : renseignée")

    if passerelle.strip() == "":
        print(f"Passerelle : manquante")
    else:
        print(f"Passerelle : renseignée")

    if dns.strip() == "":
        print(f"DNS : manquant")
    else:
        print(f"DNS : renseigné")