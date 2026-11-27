Vp = float(input("Saisir le versement periodique = "))
taux=float(input("Saisir le taux en % = "))
terme=int(input("Saisir le terme en mois = "))

solde=0

print(f'|k\tVp($)|\t\t |solde\t\t|')
for k in range(1,terme+1):
    solde=solde+Vp+(solde*taux/100)
    print(f'|{k}\t{Vp}($){round(solde,2)}\t\t|')
    print(f'__________________________')
