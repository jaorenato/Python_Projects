km=float(input('Quantos quilometros foram percorridos? '))
dias=int(input('Quantidade de dias com o carro: '))
preco=float((dias*60)+(0.15*km))
print('O valor a se pagar pelo aluguel é: {:.2f} reais'.format(preco))
