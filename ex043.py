peso=float(input('Qual é o peso: '))
alt=float(input('Qual é a altura: '))
imc=float(peso/(alt**2))
print('O imc dessa pessoa é {:.1f}'.format(imc))
if imc<18.5:
    print('Você está ABAIXO DO PESO!')
elif 18.5<imc<25:
    print('Você está com o PESO IDEAL!')
elif 25<imc<30:
    print('Você está com SOBREPESO!')
elif 30<imc<40:
    print('Você está com OBESIDADE!')
else:
    print('Você está com OBESIDADE MORBIDA!')
