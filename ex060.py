n=int(input('Informe um número: '))
i=n
f=1
print('Calculando o fatorial: ')
while i>0:
    print(' {} '.format(i), end='')
    print('x' if i>1 else '=', end='')
    f*=i
    i-=1
print(' {}'.format(f))