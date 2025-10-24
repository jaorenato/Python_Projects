a=float(input('Qual a altura da parede (em metros)? '))
l=float(input('Qual é a largura da parede (em metros)?'))
area=a*l
qtd=area/2
print('A altura da parede é {} metros e a sua largura é {} metros\nA área total: {} m²\n'.format(a,l,area),end="")
print('A quantidade de tinta vai ser {} L'.format(qtd))
