from math import *
from datetime import date


Nom=input('Entrer votre nom svp :')
AnneeNaissance=int(input('Entrer votre année de naissance :'))

age=date.today().year-AnneeNaissance

print(f'{Nom}, vous avez {age} ans')

