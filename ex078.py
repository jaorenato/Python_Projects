lista=[]
maior=menor=0
for c in range(0,5):
    lista.append(int(input('Digite um número: ')))
    if c==0:
        menor=maior=lista[c]
    else:
        if maior<lista[c]:
            maior=lista[c]
        if menor>lista[c]:
            menor=lista[c]
print('-='*15)
print(f'Os  valores são: {lista}')
print(f'O maior valor é {maior} na posição: ', end='')
for i,v in enumerate(lista):
    if v==maior:
        print(f'{i}...',end='')
print()
print(f'O menor valor é {menor} na posição: ', end='')
for i, v in enumerate(lista):
    if menor==v:
        print(f'{i}...', end='')
