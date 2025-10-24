n1=float(input('Primeira nota: '))
n2=float(input('Segunda nota: '))
media=(n1+n2)/2
if media<5:
    print('Sua média foi {:.1f}\n\33[4;31;40mREPROVADO\33[0m!!'.format(media))
elif 5>=media<=6.9:
    print('Sua média foi {:.1f}\n\33[1;33;40mRECUPERAÇÃO\33[0m!!'.format(media))
else:
    print('Sua média foi {:.1f}\n\33[4;32;40mAPROVADO\33[0m!!'.format(media))
