from random import randint
num=(randint(0,5), randint(0,5), randint(0,5), randint(0,5), randint(0,5))
print('Os valores sorteados foram: ', end='')
for n in num:
    print(f'{n} ', end='')
print(f'\nO maior valor é: {max(num)}')
print(f'O menor valor é: {min(num)}')
