l1=int(input('Digite um lado do triângulo: '))
l2=int(input('Digite outro: '))
l3=int(input('Outro: '))
if l1<l2+l3 and l2<l1+l3 and l3<l1+l2:
    print('As medidas acima formam um triângulo!')
else:
    print('As medidas não formam um triângulo!')
