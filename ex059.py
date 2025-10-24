from time import sleep
number1=int(input('Informe o primeiro valor: '))
number2=int(input('Informe o segundo valor: '))
op=r=0
print('Essas são as opções de operação:\n[1] Somar\n[2] Multiplicar\n[3] Maior\n[4] Novos números\n[5] Sair do programa')
while op!=5:
    sleep(2)
    print('-=' * 15)
    op=int(input('Escolha uma das opções: '))
    if op==5:
        print('-='*15)
        print('Finalizando...')
        sleep(1)
        break
    elif op==1:
        print('-='*15)
        r=number1+number2
        print('A soma dos números é: {}'.format(r))
    elif op==2:
        print('-='*15)
        r=number1*number2
        print('A multiplicação dos números é: {}'.format(r))
    elif op==3:
        print('-='*15)
        if number1>number2:
            print('O número {} é maior que o número {}'.format(number1,number2))
        elif number1<number2:
            print('O número {} é maior que o número {}'.format(number2,number1))
        else:
            print('Ambos os números possuem o mesmo valor')
    elif op==4:
        print('-='*15)
        number1=int(input('Informe o novo valor do primeiro número: '))
        number2=int(input('Informe o novo valor do segundo número: '))
    else:
        print('-='*15)
        print('Opção inválida!!! Tente novamente')
print('\nPrograma finalizado!')
