#crear una lista de 15 numeros generados aleatoriamente entre 1 y 50 y mostrar en una nueva lista los pares e impares; adicional si el numero 32 se encuentra entre la lista
import random

#Generar 15 números aleatorios entre 1 y 50
numeros = [random.randint(1, 50) for _ in range(16)]

#números
print("Números generados:", numeros)

# pares e impares
pares = [num for num in numeros if num % 2 == 0]
impares = [num for num in numeros if num % 2 != 0]

print("Números pares:", pares)
print("Números impares:", impares)

#está el número 32
if 32 in numeros:
    print("¡El número 32 SÍ está en la lista!")
else:
    print("El número 32 NO está en la lista")