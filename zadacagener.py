def generatorparni(a):
    for i in range(a):
        if i % 2 == 0 and i != 0:
            yield i
            
def generatorneparni(a):
    for i in range(a):
        if not i % 2 == 0:
            yield i
    
unos = int(input('Unesite neki broj: '))
print('Parni brojevi: ')
mygen1 = generatorparni(unos)
for i in mygen1:
    print(i)

print('Neparni brojevi: ')
mygen2 = generatorneparni(unos)
for i in mygen2:
    print(i)
