import math

# Saisie du rayon
r = float(input("Entrez le rayon de la sphère : "))

# Calcul du volume
V = (4 / 3) * math.pi * r**3
# Calcul de l'aire de la surface
A = 4 * math.pi * r**2

# Affichage des résultats
print("Le volume de la sphère est :", V)
print("L'aire de la surface de la sphère est :", A)