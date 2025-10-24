ma=0
me=0
for c in range(0,5):
    peso=(float(input('Peso da {} pessoa: '.format(c+1))))
    if c==0:
        ma=peso
        me=peso
    else:
        if peso>ma:
            ma=peso
        if peso<me:
            me=peso
print('O maior peso foi de {:.2f} kilos\nO menor peso foi de {:.2f} kilos'.format(ma,me))
