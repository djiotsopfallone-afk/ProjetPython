a=int(input('a= '))
b=int(input('b= '))
c=int(input('c= '))

if a>b and a>c:
    max=a
elif b>c:
    max=b
else:
    max=c

print('le max est :',max)
