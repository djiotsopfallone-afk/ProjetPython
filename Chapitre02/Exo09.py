note=float(input('saisir la note : '))

if note>100:
    print('saisir invalid')
elif note>94:
    print('Excellent') 
elif note>=85:
    print('Bien')
elif note>=70:
    print('Assez Bien')
elif note>=60:
    print('Passable')
elif note>0:
    print('Echec')
else:
    print('saisr invalid')        
