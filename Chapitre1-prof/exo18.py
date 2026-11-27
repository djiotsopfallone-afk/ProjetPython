
print('======Informations du produit 1:===========')
mht1=float(input('Entrer le montant Hors-Taxes du produit 1 :'))
n1=int(input('Entrer le nombre d\'exemplaire :'))

print('======Informations du produit 2:===========')
mht2=float(input('Entrer le montant Hors-Taxes du produit 2 :'))
n2=int(input('Entrer le nombre d\'exemplaire :'))

print('======Informations du produit 3:===========')
mht3=float(input('Entrer le montant Hors-Taxes du produit 3 :'))
n3=int(input('Entrer le nombre d\'exemplaire :'))

mht=mht1*n1+mht2*n2+mht3*n3

mtps=mht*0.05
mtvq=mht*0.09975

mttc=mht+mtps+mtvq

print(f'Le montant avec taxes fédérale (mtps) est : {round(mtps,3)} $')
print(f'Le montant avec taxes provincial (mtvq) est : {round(mtvq,3)} $')
print(f'Le montant total à payer est : {round(mttc,3)} $')
print("====Merci d'avoir magasiné chez nous=========")
print("==================Merci======================")
