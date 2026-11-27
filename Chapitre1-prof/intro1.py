# Partie 1 : Les variables et types

print("Bonjour")
print('Bonjour')
print("L'administration")
print('L\'administration')

# ----Ceci est un commentaire ----
'''
    Bloc en commentaire
'''

a=5
b=5.5
c='a'
d='ab'
e=True

print("a=",a)
print(f'b={b}')
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(int(b))
print(float(a))
print(int(e))

# Partie 2 : La lecture : instruction Lire()

'''
     var a : entier;
     ecrire("Saisir la valeur de a :");
     lire(a);
'''

a= int(input("Saisir la valeur de a :"))
b= int(input("Saisir la valeur de b :"))

somme=a+b
print(f'La somme de {a} et {b} est : {somme}')


