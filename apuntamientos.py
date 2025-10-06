"ejercicios bootcamp analisis de datos"
"semana 2 sesion 3"

import random;
frutas=["uvas","pera","manzana","banano"]
print(frutas[0]) #accede a primer elemento de la lista
print(frutas[-1]) #accede al ultimo elemento de la lista
print("_______")
#recorrer toda la lista de elementos
for elemento in frutas:
    print(elemento)
    print("________") #es solo para separar
#remover manzana???
frutas.remove("manzana")
del frutas [2]
print(frutas)
if "manzana" in frutas:
    print("manzana se encuentra en la lista")
else:
    print("manzana no se encuentra en la lista")
#contar elementos de lista
print(f"la lista de frutas contiene {len (frutas)} elemento")
#contar elementos de la lista menor o igual a 4 letras
f_corta = [f for f in frutas if len(f) <=4]
print(f"la lista cuenta con {f_corta} frutas con nombres cortos")
print(f"las frutas con nombres cortos son {f_corta}")

#f_corta2 = []
#for f in frutas:
 #   if len(f)<=4:
  #      f_corta.append(f)
  
n=random.randint(1,10)
print(f"numero aleatorio {n}")

#crear una lista de 15 numeros generados aleatoriamente entre 1 y 50 y mostrar en una nueva lista los pares e impares; adicional si el numero 32 se encuentra entre la lista

Rannumber=random.randint(1,50)
#R_corta = [R for R in Rannumber if len(R) /2]

Rannumber = []
for R in Rannumber:
     if range(R)<=15:    
        Rannumber.append(R)
        print(R)
