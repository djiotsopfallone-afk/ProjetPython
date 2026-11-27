'''
a = 11
b = 3
c = a%b
a = a - c
b = b + c
print (f'A = {a}, B = {b} et C = {c}')
print ('A = ', a, 'B', b, 'et c = ',c)

'''
'''
a, b, c, d, = 4, 5, 6, 7
a, b, c, d = b, d, a, c
a, b, c, d = c+d, b-a, a*d, 13//b
a, b, c, d = c**b, d%a, 7-b, 3*c

print (f'a= {a}, b= {b}, c= {c}, d= {d}')
'''

T =int(input("Saisir la valeur du temps en seconde :"))

H=T//3600
R=T%3600
M=R//60
S=R%60

print(f'{H}:{M}:{S}')