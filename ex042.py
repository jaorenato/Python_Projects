l1=int(input('Digite um lado do triângulo: '))
l2=int(input('Digite outro: '))
l3=int(input('Outro: '))
if l1<l2+l3 and l2<l1+l3 and l3<l1+l2:
    print('As medidas acima formam um triângulo!')

    if l1 == l2 == l3:
        print('Todos os lados são iguais.\nLogo é um triângulo equilátero!')
    elif (l1 == l3 and l1 != l2) or (l2 == l3 and l2 != l1) or (l1 == l2 and l1 != l3):
        print('Apenas dois dos 3 lados são iguais.\nLogo é um triângulo isósceles!')
    else:
        print('Todos os lados são diferentes entre si.\nLogo é um triâmgulo escaleno!')

else:
    print('As medidas não formam um triângulo!')
