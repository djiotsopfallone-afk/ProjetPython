print("******************************************************")
print("*** Calcule du montant total toutes taxes comprises ***")
print("****************************************************")
print()
mht1=float(input('Saisissez le prix de l’article 1 : '))
mht2=float(input('Saisissez le prix de l’article 2 : '))
mht3=float(input('Saisissez le prix de l’article 3 : '))

print()
mht=mht1+mht2+mht3
print(f"Le montant total sans taxes est : {round(mht,2)} $")

if mht<200:
    T=30
    R=0
elif mht<=499.99:
    T=0
    R=0
elif mht<=999.99:
    T=0
    R=0.05*mht
else:
    T=0
    R=0.1*mht

mht=mht+T-R
mtps=mht*0.05
mtvq=mht*0.09975
mttc=mht+mtps+mtvq
print()
print(f"Le montant total est : {round(mht,2)} $")
print(f"La taxe fédérale est : {round(mtps,2)} $")
print(f"La taxe provinciale est : {round(mtvq,2)} $")
print()
print(f"Le montant à payer est : {round(mttc,2)} $")

if R!=0:
    print(f"Vous avez bénéficier d’un rabais de : {round(R,2)} $")
else:
    print(f"Vous n'avez pas bénéficier d’un rabais")

print()
print("Merci d’avoir magasiner chez nous.")
print("Nous sommes heureux de vous servir une autre fois")

