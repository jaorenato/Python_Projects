n=int(input('Digite um número: '))
nu=int(input('Outro: '))
if n>nu:
    print('O Primeiro número \33[1;32;40m{}\33[0m é maior que o \33[4;31;40m{}\33[0m'.format(n,nu))
elif nu>n:
    print('O Segundo número \33[1;32;40m{}\33[0m é maior que o \33[4;31;40m{}\33[0m'.format(nu,n))
else:
    print('Não existe valor maior. \33[1;33;40mOS DOIS SÃO IGUAIS!\33[0m')
