M=int(input('M= '))
H=int(input('H= '))

if M<=0 and M>59 :
    print('veuillez saisir une minute correcte')
else:
    M+=1
    if (M==60):
        M=0
        H=H+1
    if H==24:
        H=0
    print(f'Apres une minute 1\'heure est : {H}:{M}')    
            