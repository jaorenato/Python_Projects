sex = str(input('Informe seu sexo (F) Feminino ou (M) Masculino: ')).upper().strip()[0]
while sex not in 'MF':
     sex=str(input('Dados inválidos. Por favor, informe seu sexo: ')).upper().strip()[0]
print('Sexo {} registrado com sucesso!'.format(sex))
