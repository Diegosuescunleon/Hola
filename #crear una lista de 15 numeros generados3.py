import random

#Crear listas vacías
numeros = []
pares = []
impares = []

#Generar 15 números aleatorios
for i in range(16):
    num = random.randint(1, 50)
    numeros.append(num)
    
    #es par o impar
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

#Mostrar resultados
print("Números generados:", numeros)
print("Números pares:", pares)
print("Números impares:", impares)

#está el 32
encontrado = False
for num in numeros:
    if num == 32:
        encontrado = True
        break

if encontrado:
    print("¡El número 32 SÍ está en la lista!")
else:
    print("El número 32 NO está en la lista")