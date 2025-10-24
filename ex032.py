from datetime import date
year=int(input('Digite um ano qualquer ou (0) para analiser o ano atual: '))
if year==0:
    year=date.today().year
if year%4==0 and year%100!=0 or year%400==0:
    print('O ano {} é bissesto!'.format(year))
else:
    print('O ano {} não é bissesto!'.format(year))
