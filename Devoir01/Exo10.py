ethernet = input("Lien Ethernet actif (oui/non) : ").strip().lower()
ip = input("Adresse IPv4 configurée (oui/non) : ").strip().lower()
ping = input("Ping de la passerelle réussi (oui/non) : ").strip().lower()
dns = input("Résolution DNS réussie (oui/non) : ").strip().lower()

if ethernet not in ["oui", "non"] or ip not in ["oui", "non"] or ping not in ["oui", "non"] or dns not in ["oui", "non"]:
    print("Saisie invalide")
elif ethernet == "non":
    print(f"Vérifier le câble ou le commutateur")
elif ip == "non":
    print("Vérifier DHCP ou la configuration IP")
elif ping == "non":
    print(f"Vérifier la passerelle ou le réseau local")
elif dns == "non":
    print(f"Vérifier le serveur DNS")
else:
    print(f"Connexion fonctionnelle")