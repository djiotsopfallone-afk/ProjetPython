'''
from math import *
from datetime import datetime

#print(datetime.today().minute)
Nom=input('Entre votre nom svp :')
AnneNaissance=int(input('Enter votre annee de naissance :'))
age=date.today().year-AnneNaissance
print(f'{nom}, vous avez {age} ans')
'''
# Saisie des informations
annee_actuelle = int(input("Entrez l'année actuelle : "))
nom = input("Entrez votre nom : ")
annee_naissance = int(input("Entrez votre année de naissance : "))

# Calcul de l'âge
age = annee_actuelle - annee_naissance

# Affichage du résultat
print("Nom :", nom)
print("Âge :", age, "ans")