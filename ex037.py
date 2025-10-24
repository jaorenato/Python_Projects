n=int(input('Digite um número: '))
print('''Você deseja converter seu número para
 BINÁRIO (1)
 HEXADECIMAL (2) 
 OCTAL (3):  ''')
a=int(input('Sua opção: '))
if a==1:
    print('\n\33[1;32;40mO número {} convertido em binário é: {}'.format(n,bin(n)[2:]))
elif a==2:
    print('\n\33[4;31;45mO número {} convertido em hexadecimal é: {}'.format(n, hex(n)[2:]))
elif a==3:
    print('\n\33[3;37;47mO número {} convertido em octal é: {}'.format(n, oct(n)[2:]))
else:
    print('Valor indefinido!')
