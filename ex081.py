num=[]
while True:
    num.append(int(input('Digite um valor: ')))
    r=str(input('Deseja continuar? ')).strip().upper()
    if r in 'Nn':
        break
print('-='*30)
num.sort(reverse=True)
print(f'Foram digitados {len(num)}')
print(f'A lista invertida é: {num}')
if 5 in num:
    print('O número 5 aparece!')
else:
    print('O número 5 não aparece')
