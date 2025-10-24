from random import randint
from time import sleep
print('{:=^40}'.format(' JOKENPO '))
list=('Pedra','Papel','Tesoura')
comp=randint(0,2)
print('Suas opções:\n[0] PEDRA\n[1] PAPEL\n[2] TESOURA')
player=int(input('Qual será sua jogada: '))
sleep(1)
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!')
print('=-'*15)
print('O computador escolheu: {}'.format(list[comp]))
print('O jogador escolheu: {}'.format(list[player]))
print('=-'*15)
if player==0:
    if comp==0:
        print('EMPATE')
    elif comp==1:
        print('O COMPUTADOR VENCEU!')
    elif comp==2:
        print('O JOGADOR VENCEU!')
elif player==1:
    if comp==0:
        print('JOGADOR VENCEU!')
    elif comp==1:
        print('EMPATE')
    elif comp==2:
        print('COMPUTADOR VENCEU!')
elif player==2:
    if comp==0:
        print('O COMPUTADOR VENCEU!')
    elif comp==1:
        print('O JOGADOR VENCEU!')
    elif comp==2:
        print('EMPATE')
        