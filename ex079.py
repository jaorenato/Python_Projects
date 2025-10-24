num=list()
while True:
    n=int(input('Adicione um número: '))
    if n not in num:
        num.append(n)
        print(f'Número adicionado com sucesso!')
    else:
        print(f'Valor duplicado! Não será adicionado.')
    r=str(input('Deseja continuar? ')).strip().upper()
    if r in 'Nn':
        break
print('-='*30)
num.sort()
print(f'A lista: {num}')
