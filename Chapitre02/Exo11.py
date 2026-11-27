Ventes=float(input('Saisissez la vente : '))

if Ventes<=25000 :
    salaire=2000
elif Ventes<=50000 :
    salaire=2500 + (Ventes * 0.01)
elif Ventes<=75000 :
    salaire=3000 + (Ventes * 0.02)
elif Ventes<=100000 :
    salaire=3500 + (Ventes * 0.03)

else :
    salaire=4000 + (Ventes * 0.05)
print(f'Le salaire de lemploye est : {round(salaire,2)} $')