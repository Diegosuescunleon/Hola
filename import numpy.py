import numpy
print()
lista =[1,2,3]
areglo= numpy.array(lista)
print(f"lista {lista}")
print(f"arreglo {areglo}")
b=lista + areglo
print(f"combinar {b}")
array_lista = areglo.tolist()
union = array_lista + lista
print(f"areglo to list{array_lista}")
print(f"union de las listas {union}")