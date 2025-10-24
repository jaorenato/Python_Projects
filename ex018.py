import math
from math import sin,cos,tan,radians
ang=float(input('Digite o valor de um ângulo qualquer: '))
sen=sin(math.radians(ang))
cos=cos(math.radians(ang))
tan=tan(math.radians(ang))
print('Seno: {:.2f}\nCosseno: {:.2f}\nTangente: {:.2f}'.format(sen, cos, tan))
