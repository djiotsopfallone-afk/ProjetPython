choix=int(input('Taper 1 pour une conversion en Fahrenheit ou 2 pour conversion en Celsius'))
temperature=float(input('Temperature = '))

if choix==1:
    temperature=float(input('saisir la temperature en Celsius = '))
    temperature=32+(9*temperature)/5
    print(f'La temperature en Fahrenheit est : {round(temperature,3)}')
elif choix==2:
    temperature=float(input('saisir la temperature en Fahrenheit = '))
    temperature=5*(temperature-32)/9
    print(f'La temperature en Celsius est : {round(temperature,3)}')
else:
    print('Tapez 1 ou 2 svp !')