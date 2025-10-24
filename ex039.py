from datetime import date
ano=int(input('Escreva o ano de seu nascimento: '))
sex=str(input('Escreva o seu sexo: '))
age=date.today().year-ano
if age<18:
    print('Você tem {} anos\nAinda vai se alistar no ano {}!'.format(age,ano+18))
elif age==18:
    print('HORA DE SE ALISTAR!\nVocê tem {} anos, aliste-se IMEDIATAMENTE\nAno de alistamento:{}'.format(age,date.today().year))
else:
    print('Você já tem {} anos\nPASSOU DO TEMPO\nDeveria se alistar no ano {}!'.format(age,ano+18))
