total = int(input("Nombre total de ports : "))
occupes = int(input("Nombre de ports occupés : "))

libres = total - occupes
pourcentage = (occupes / total) * 100

print(f"Ports libres :", libres)
print(f"Pourcentage de ports occupés :{ round(pourcentage,2) } %")