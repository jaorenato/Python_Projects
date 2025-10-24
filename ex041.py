from datetime import date
year=int(input('Ano de nascimento:'))
age=date.today().year-year
if age<=9:
    print('Você tem {} anos\nVOCÊ É MIRIM!'.format(age))
elif age>9 and age<=14:
    print('Você tem {} anos\nVOCÊ É INFANTIL!'.format(age))
elif 14<age<=19:
    print('Você tem {} anos\nVOCÊ É JUNIOR!'.format(age))
elif 19<age<=25:
    print('Você tem {} anos\nVOCÊ É SÊNIOR!'.format(age))
else:
    print('Você tem {} anos\nVOCÊ É MASTER!'.format(age))

