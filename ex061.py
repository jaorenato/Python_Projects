print('-='*20)
print('PROGRESSÃO ARITMÉTICA')
print('-='*20)
n=int(input('Informe o número: '))
r=int(input('Informe a razão: '))
termo=n
c=1
while c<=10:
    print('{} -> '.format(termo), end='')
    termo+=r
    c+=1
print('FIM')