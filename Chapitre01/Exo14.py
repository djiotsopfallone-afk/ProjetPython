import math

# Saisie du rayon et de la hauteur
r = float(input("Entrez le rayon de la canette : "))
h = float(input("Entrez la hauteur de la canette : "))

# Calcul de la surface totale
A = 2 * math.pi * r**2 + 2 * math.pi * r * h

# Calcul du volume
V = math.pi * r**2 * h

# Affichage des résultats
print("La surface de la canette est :", A)
print("Le volume de la canette est :", V)