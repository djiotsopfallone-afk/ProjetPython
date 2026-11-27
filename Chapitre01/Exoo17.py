
# Saisie du montant hors taxe
mht = float(input("Entrez le montant hors taxe : "))

# Calcul des taxes
mtps = mht * 5 / 100
mtvq = mht * 9.975 / 100

# Calcul du montant total toutes taxes comprises
mttc = mht + mtps + mtvq

# Affichage des résultats
print("Montant hors taxe (MHT) :", round(mht, 2), "$")
print("Montant de la TPS (MTPS) :", round(mtps, 2), "$")
print("Montant de la TVQ (MTVQ) :", round(mtvq, 2), "$")
print("Montant total TTC (MTTC) :", round(mttc, 2), "$")
