n=c=s=0
while True:
    n=int(input('Informe um número: '))
    if n==999:
        break
    s+=n
    c+=1
print(f'Foram utilizados {c} números e a soma deu {s}')
