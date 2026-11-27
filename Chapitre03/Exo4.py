Var=True
a,b=1,1
while Var:
   Var=(a+2)>b
   a,b=a+1, b+2
   print(f'| {a}  | {b}  |{Var}')
