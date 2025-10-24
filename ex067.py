print('-='*10)
print('TABUADA')
print('-='*10)
n=0
while True:
    n=int(input('Informe o número: '))
    if n<0:
        break
    for i in range (0,11):
        print(f'{i} x {n} = {i*n}')
print('FIM')
