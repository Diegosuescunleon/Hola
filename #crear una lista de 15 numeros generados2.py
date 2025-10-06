import random

# Generar 15
# k=15)
numeros = random.randint(range(1, 51), k=15)

# Mostrar números generados
print("Números generados:", numeros)

#pares e impares
pares = list(filter( x: x % 2 == 0, numeros))
impares = list(filter( x: x % 2 != 0, numeros))

#Mostrar pares e impares
print("Números pares:", pares)
print("Números impares:", impares)

#está el 32, count()
cantidad_32 = numeros.count(32)
if cantidad_32 > 0:
    print(f"¡El número 32 SÍ está en la lista! (aparece {cantidad_32} vez/veces)")
else:
    print("El número 32 NO está en la lista")