temps = float(input("Entrez le temps de réponse en ms : "))

if temps < 0:
    print("Mesure invalide")
elif temps <= 20:
    print("Connexion excellente")
elif temps <= 60:
    print("Connexion bonne")
elif temps <= 150:
    print("Connexion moyenne")
else:
    print("Connexion lente")