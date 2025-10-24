s=int(0)
cont=int(0)
for c in range(1,500,2):
    if c%3==0:
        cont+=1
        s+=c
print('A soma dos {} números deram {}'.format(cont,s))
