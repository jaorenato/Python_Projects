print('*'*20)
print('PREGRESSÃO ARITMÉTICA')
print('*'*20)
r=int(input('Informe a razão da sua PA: '))
termo=int(input('Informe o primeiro termo dessa sua PA: '))
dec=termo+(10-1)*r
for c in range(termo,dec+r,r):
    print('{} -> '.format(c),end=' ')
print('FIM')
