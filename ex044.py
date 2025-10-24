preco=float(input('Valor: '))
pag=int(input('Forma de pagamento (1)dinheiro/cheque, (2)crédito, (3)2x ou (4)3x: '))
val=float(0)
if pag==1:
    val=preco-(preco*0.10)
    print('O produto de R${:.2f} ficou R${:.2f}'.format(preco,val))
elif pag==2:
    val=preco-(preco*0.05)
    print('O produto de R${:.2f} ficou R${:.2f}'.format(preco,val))
elif pag==3:
    print('O produto de R${:.2f} ficou R${:.2f}'.format(preco,preco))
else:
    val=preco+(preco*0.20)
    print('O produto de R${:.2f} ficou R${:.2f}'.format(preco,val))
