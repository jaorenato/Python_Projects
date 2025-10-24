print('-='*15)
print('PROGRESSÃO ARITMÉTICA')
n=int(input('Informe o termo: '))
r=int(input('Informe a razão: '))
termo=n
c=1
t=0
m=10
while m!=0:
    t+=m
    while c<=t:
        print('{} -> '.format(termo),end='')
        termo+=r
        c+=1
    print('PAUSA')
    m=int(input('Quantos termos deseja mostrar a mais? '))
print('Finalizado com {} termos'.format(t))