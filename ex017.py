import math
op=float(input('Digite o comprimento do cateto oposto do triângulo retângulo: '))
adj=float(input('Digite o comprimento do cateto adjacente do triângulo retângulo: '))
hip=math.hypot(op,adj)
print('O valor da hipotenusa com o cateto oposto {:.2f} e o adjacente {:.2f} é: {:.2f}'.format(op,adj,hip))
