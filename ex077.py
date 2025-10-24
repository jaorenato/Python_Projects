words=('aprender', 'linguagem', 'tuplas', 'milho', 'gratuito', 'guilhotina')
for p in words:
    print(f'\nNa palavra {p.upper()} temos: ', end='')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(f'{letra}', end=' ')
