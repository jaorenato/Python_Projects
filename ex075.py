num=(int(input('Digite um número: ')), int(input('Digite outro número: ')), int(input('Digite mais um número: ')), int(input('Digite o último número: ')))
print(f'Os números digitados foram: {num}')
print(f'O valor 9 apareceu {num.count(9)} vezes')
if 3 in num:
    print(f'O valor 3 apareceu na {num.index(3)+1}º posição')
else:
    print('Não há o valor 3 em sua lista!')
print('O valores pares são: ', end='')
for n in num:
    if n%2==0:
        print(f'{n} ', end='')
