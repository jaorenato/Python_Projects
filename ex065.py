resp='S'
soma=media=qtd=maior=menor=0
while resp in 'Ss':
    num=int(input('Digite um número: '))
    qtd+=1
    soma+=num
    if qtd==1:
        maior=num
        menor=num
    else:
        if num>maior:
            maior=num
        if num<menor:
            menor=num
    resp=str(input('Deseja continuar? [S/N]: ')).upper().strip()[0]
media=soma/qtd
print('Você digitou {} números.\nA média deles foi {}.\nO maior é {} e o menor é {}'.format(qtd,media,maior,menor))
