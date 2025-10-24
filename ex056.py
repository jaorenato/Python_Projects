m=0
t=0
mi=0
name=''
cont=0
for c in range(0,4):
    print('='*15)
    print(' {}º PESSOA '.format(c+1))
    print('='*15)
    nome=(str(input('Nome: '))).strip()
    idade=int(input('Idade: '))
    sex=str(input('Sexo Feminino (F) ou Masculino (M) : ')).strip()
    t+=idade
    if c==0 and sex=='M':
        mi=idade
        name=nome
    if sex=='M'and idade>mi:
        mi=idade
        name=nome
    if sex=='F' and idade<18:
         cont+=1
m=float(t/4)
print('A média das idades é {}\nO nome do homem mais velho é {}\nE há {} mulheres menores de idade.'.format(m,name,cont))
