sal=float(input('Escreva o salário do funcionário: '))
if sal>1250:
    new=sal+(sal*0.10)
else:
    new=sal+(sal*0.15)
print(' Quem ganhava {:.2f} agora possui um novo salário de R${:.2f}'.format(sal,new))
