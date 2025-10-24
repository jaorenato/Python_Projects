lista=('Caderno', 15.90, 'Lapis', 3, 'Caneta', 4.50, 'Mochila', 32.99, 'Lancheira', 13.90)
print('='*40)
print(f'{"LISTAGEM DE PREÇOS":^40}')
print('='*40)
for pos in range(0, len(lista)):
    if pos%2==0:
        print(f'{lista[pos]:.<30}', end='')
    else:
        print(f'R${lista[pos]:>7.2f}')
