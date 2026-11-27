# Saisie des valeurs
A = int(input("Entrez la valeur de A : "))
B = int(input("Entrez la valeur de B : "))
C = int(input("Entrez la valeur de C : "))

# Permutation
T = C
C = B
B = A
A = T

# Affichage des valeurs après permutation
print("Après permutation :")
print("A =", A)
print("B =", B)
print("C =", C)