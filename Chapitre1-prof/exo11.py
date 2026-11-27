T= int(input("Saisir la valeur du temps en seconds :"))

H=T//3600
R=T%3600
M=R//60
S=R%60

print(f'{H}:{M}:{S}')
