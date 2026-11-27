from math import *

rayon=float(input('Entrer la valeur du rayon :'))
hauteur=float(input('Entrer la valeur de la hauteur :'))

Volume=pi*(rayon**2)*hauteur
Aire=(2*pi*rayon**2)+(2*pi*rayon*hauteur)

print(f'Le volume est : {round(Volume,2)}')
print(f"L'aire est : {round(Aire,2)}")