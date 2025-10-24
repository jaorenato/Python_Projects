n=s=0
while n!=999:
    n=int(input('Digite um número [999 para parar]: '))
    if n!=999:
        s+=n
    else:
        break
print('A soma dos números é: {}'.format(s))
