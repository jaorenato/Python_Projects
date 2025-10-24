import random
from time import sleep
print('======GAME======')
num=int(random.randint(0,5))
number=int(input('Escolha um número de 0 á 5: '))
print('-=-'*20)
print('Processando...')
sleep(3)
if number==num:
    print('Parabéns! Você acertou.')
else:
    print('Você perdeu! O número era {}!'.format(num))