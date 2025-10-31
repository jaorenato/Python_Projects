from random import randint
from time import sleep
comp=randint(0,10)
n=-1
c=0
print('O computador pensou em um número entre 0 à 10...')
while n!=comp:
    print('-='*15)
    n=int(input('Adivinhe: '))
    print('Processando...')
    print('-='*15)
    sleep(1)
    if n==comp:
        c+=1
        print('Parabens você acertou em {} tentativas!'.format(c))
        break
    elif n<comp:
        print('O número é maior...')
        c+=1
        os.system("cls" if os.name == "nt" else "clear")
    else:
        print('O número é menor...')
        c+=1
        os.system("cls" if os.name == "nt" else "clear")
