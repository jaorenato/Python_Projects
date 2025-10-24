num=int(input('Digite um número: '))
t=0
for c in range(1,num+1):
    if num%c==0:
        print('\33[32m',end=' ')
        t+=1
    else:
        print('\33[31m',end=' ')
    print('{}'.format(c),end=' ')
print('\n\33[mO número {} foi divisível {} vezes'.format(num,t))
if t==2:
    print('O ŃUMERO É PRIMO!!!')
else:
    print('O NÚMERO NÃO É PRIMO!!!')
