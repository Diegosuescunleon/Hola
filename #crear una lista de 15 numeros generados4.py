import random
numeros = []
pares = []
impares = []

for R in range(16):
    num = random.randint(1, 50)
    numeros.append(num)
print (numeros)

par=[t for t in numeros if not t%2]
print(par)
inpar=[t for t in numeros if  t%2]
print(inpar)


treintaidos = False
for num in numeros:
    if num == 32:
        treintaidos = True
        break

if treintaidos:
    print("El nunero 32 Si esta")
else:
    print("El numero 32 NO esta")