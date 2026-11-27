print('Calcul de somme : ')
N=int(input('N = '))

if N>=0:
    somme=0
    chaine="somme = "
    for X in range(1,N+1):
        somme=somme+X
        if X<N:
            chaine=chaine+str(X)+"+"
        print(f'{chaine} = {somme}')
else:
    print('Veuillez saisir une valeur valide !!')
