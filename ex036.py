sal=float(input('Quanto vocẽ ganha de salário? '))
val=float(input('Valor da casa: '))
anos=int(input('Quantos anos você quer pagar: '))
m=val/(anos*12)
if (sal*0.3)>=m:
    print('\033[1;32;40mEMPRÉSTIMO APROVADO\033[m!!')
else:
    print('\033[1;31;40mEMPRÉSTIMO REPROVADO\033[m!!')
