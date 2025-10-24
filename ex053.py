frase=str(input('Digite uma frase: ')).strip().upper()
palavra=frase.split()
junto=''.join(palavra)
inv=''
for letra in range(len(junto)-1,-1,-1):
    inv+=junto[letra]
print(junto,inv)
if junto==inv:
    print('A FRASE É UM PALÍNDROMO!')
else:
    print('A FRASE NÃO É UM PALÍNDROMO!')
