print('Les nombre positifs inferieurs a un nombre donne : ')
N=int(input('N = '))
if N>1:
    for i in range(1,N):
        print(i,end=' ')
        print()
    for i in range(N-1,0,-1):
        print(i,end=' ')

else:
    print(f'Veuillez saisir une valeur superieur a 1 :')
