total=mil=barato=0
pb=stop=' '
print('-='*15)
print('{:^10}'.format('LOJA DO BARATÃO'))
print('-='*15)
while True:
    if stop=='S':
        break
    nome=str(input('Produto: '))
    price=float(input('Preço: '))
    total+=price
    c=+1
    if price>1000:
        mil+=1
    if c==1:
        barato=price
        pb=nome
    if barato>price:
        barato=price
        pb=nome
    while stop not in 'SN':
        stop=str(input('Deseja finalizar a compra? Sim ou Não: ')).upper().strip()[0]
    print('*'*15)
print(f'O total gasto na compra foi: R${total:.2f}')
print(f'A quantidade de produtos que custam mais de 1000 é {mil}')
print(f'O produto mais barato foi {pb} custa R${barato:.2f}')
