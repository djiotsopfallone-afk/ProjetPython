
import math

# Saisie des coefficients
a = float(input("Entrez le coefficient a : "))
b = float(input("Entrez le coefficient b : "))
c = float(input("Entrez le coefficient c : "))

# Vérification du coefficient a
if a == 0:
    print("Ce n'est pas une équation du deuxième degré.")
else:
    # Calcul du discriminant
    delta = b**2 - 4*a*c

    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)

        print("Deux solutions réelles distinctes :")
        print("x1 =", x1)
        print("x2 =", x2)

    elif delta == 0:
        x = -b / (2*a)

        print("Une solution réelle double :")
        print("x =", x)

    else:
        print("Aucune solution réelle.")
