d=int(input('Informe a distância da viagem: '))
if d<=200:
    n=float(0.50*d)
    print('A passagem irá custar R${:.2f}!'.format(n))
else:
    n=float(0.45*d)
    print('A passagem irá custar R${:.2f}'.format(n))
