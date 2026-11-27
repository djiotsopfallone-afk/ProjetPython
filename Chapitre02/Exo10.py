mot_de_pass=input('saisir un mot de pass : ')
longeur=len(mot_de_pass)
print(f'longeur : {longeur}')

if longeur<=8:
    print('Trop court')
elif longeur<=12:
    print('Acceptable')
elif longeur<=16:
    print('Fort')
else:
    print('Tres fort')        