# Ma premiere calculatrice en Python
nombre1 = float(input("Entrez le premier nombre: "))
nombre2 = float(input("Entrez le deuxième nombre: "))
operation = input("Entrez l'opération (+, -, *, /): ")

if operation == "+":
    resultat = nombre1 + nombre2
elif operation == "-":
    resultat = nombre1 - nombre2
elif operation == "*":
    resultat = nombre1 * nombre2
elif operation == "/":
    resultat = nombre1 / nombre2

print("Le résultat est:", round(resultat, 2))