from time import sleep
qtdp=qtdh=qtdm=0
c=' '
while True:
    if c=='N':
        break
    sleep(1)
    s=' '
    while s not in 'MF':
        s=str(input('Informe seu sexo: ')).upper().strip()[0]
    i=int(input('Informe sua idade: '))
    if i>18:
        qtdp+=1
    if s=='M':
        qtdh+=1
    if s=='F' and i<15:
        qtdm+=1
    while c not in 'SN':
        c=str(input('Deseja continuar a pesquisa: ')).upper().strip()[0]
    print('-='*15)
print(f'A quantidade de pessoas maiores de idade é {qtdp}.\nA quantidade de homens foram {qtdh}.\nA quantidade de mulheres menores de idade foi {qtdm}.')
