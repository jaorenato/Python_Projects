km=int(input('Informe a velocidade percorrida: '))
if km>80:
    n=km-80
    print('VOCÊ FOI MULTADO!\nO valor da sua multa é R${}'.format(n*7))
else:
    print('Parabéns! Você dirigiu dentro do limite permitido.')
