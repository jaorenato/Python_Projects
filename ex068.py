from time import sleep
from random import randint
v=0
while True:
    j=int(input('Diga um valor: '))
    c=randint(0,10)
    total=j+c
    tipo=' '
    while tipo not in 'PI':
        tipo=str(input('Par ou Impar? ')).upper().strip()[0]
    print(f'Você jogou {j} e o computador jogou {c}. O total é {total}!')
    print(f'DEU PAR' if total%2==0 else 'DEU IMPAR')
    if tipo=='P':
        if total%2==0:
            print('VOCÊ VENCEU!')
            v+=1
        else:
            print('VOCẼ PERDEU')
            break
    elif tipo=='I':
        if total%2==1:
            print('VOCẼ VENCEU')
            v+=1
        else:
            print('VOCẼ PERDEU')
            break
    print('Vamos jogar novamente...')
    sleep(1)
print(f'GAME OVER! Vocẽ ganhou {v} vezes!')
