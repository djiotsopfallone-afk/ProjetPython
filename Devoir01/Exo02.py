taille = float(input("Entrez la taille du fichier en Mo : "))
debit = float(input("Entrez le débit en Mb/s : "))

temps = taille * 8 / debit

print(f"Durée du transfert :", temps, "secondes")