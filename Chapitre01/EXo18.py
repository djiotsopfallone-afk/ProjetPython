
# Saisie du premier article
prix1 = float(input("Entrez le prix HT du premier article : "))
qte1 = int(input("Entrez le nombre d'exemplaires : "))

# Saisie du deuxième article
prix2 = float(input("Entrez le prix HT du deuxième article : "))
qte2 = int(input("Entrez le nombre d'exemplaires : "))

# Saisie du troisième article
prix3 = float(input("Entrez le prix HT du troisième article : "))
qte3 = int(input("Entrez le nombre d'exemplaires : "))

# Calcul du montant total hors taxe
totalHT = (prix1 * qte1) + (prix2 * qte2) + (prix3 * qte3)

# Calcul des taxes
TPS = totalHT * 0.05
TVQ = totalHT * 0.09975

# Calcul du montant total toutes taxes comprises
totalTTC = totalHT + TPS + TVQ

# Affichage du résultat
print("Montant total hors taxe :", round(totalHT, 2), "$")
print("Montant de la TPS :", round(TPS, 2), "$")
print("Montant de la TVQ :", round(TVQ, 2), "$")
print("Montant total TTC :", round(totalTTC, 2), "$")

# Message de courtoisie
#print("Merci pour votre achat et bonne journée !")
