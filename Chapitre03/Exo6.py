print('Les nombre positifs inferieurs a un nombre donne : ')
N=int(input('N = '))
if N>1:
    i=1
    while i<N:
        print(i,end=' ')
        i+=1
        print()

        i=N-1
    while i>=1:
            print(i,end=' ')
            i-=1

else:
    print('Veuillez saisir une valeur superieur a 1 :')            