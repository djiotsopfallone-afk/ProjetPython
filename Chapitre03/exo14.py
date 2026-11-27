import time
n=int(input("Saisir les secondes = "))

while n>0:
    print(f'Redemarrage dans {n} secondes')
    n=n-1
    time.sleep(1)

print('Redemarrage du routeur')   