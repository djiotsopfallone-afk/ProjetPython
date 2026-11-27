import sys
nb=int(input('Saisir le nombre de copies : '))


if nb<=0:
    prix=0
    print('nb copies doit etre positif')
    sys.exit()
elif nb<=15:
    prix=nb*0.15
elif nb<=45:
    prix=(15*0.15)+(nb-15)*0.12
elif nb<=99:
    prix=(15*0.15)+(30*0.12)+(nb-54)*0.10
else:
    prix=(15*0.15)+(30*0.12)+(54*0.10)+(nb-99)*0.05

print(f'Total hors-taxes à payer est : {round(prix,2)} $')