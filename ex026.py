f=str(input('Digite alguma frase: ')).upper().strip()
print('A letra "A" aparece {} vezes'.format(f.count('A')))
print('Na posição {} a letra "A" aparece pela primeira vez'.format(f.find('A')+1))
print('Na posição {} a letra "A" aparece pela última vez'.format(f.rfind('A')+1))