#numeros =[10,8,45,26,7] mostrar el mayor el menor y la suma

numeros = [10,8,45,26,7]

n= numeros.sort
print (sorted(numeros))

suma_total= sum(numeros)
maximo = max(numeros)
minimo = min(numeros)

print (f" los resultados son {maximo, minimo, suma_total}")

funcionprueba = lambda a: print(f"{sorted(a)} el numero mayor es: {max(numeros)}, el numero menor es: {min(a)}, la suma es: {sum(numeros)}")
print (funcionprueba(numeros))












#n = lambda numeros, p: [p if i is max(numeros) else min(numeros)]
#print (f"cambia con lambda {n(numeros,0)}")

#u = max(numeros)
#i = min (numeros)
#o = numero*2
#e = sum (numeros+o)
#return n,u,i,o


#def suma(a,b):
#    sum= suma + Numeros
#    return sum
