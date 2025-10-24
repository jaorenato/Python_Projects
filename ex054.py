from datetime import date
atual=date.today().year
tmaior=0
tmenor=0
for pess in range(0,7):
    ano=int(input('Qual o ano de nascimento da pessoa {}: '.format(pess+1)))
    id=atual-ano
    if id>=18:
        tmaior+=1
    else:
        tmenor+=1
print('Ao todo tivemos {} pessoas que são maiores de idade\nE {} são menores de idade'.format(tmaior,tmenor))
