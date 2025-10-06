

import random
num =[]
for i in range (15):
    num.append(random.randint(1,10))
print(num)
print(sum(num))
print(max(num))
print(min(num))
prom = sum (num)/15
print (prom)
num2=num[::-1]
print(num[::-1])
print(num[-1])
print(set(num))
print(type(num))
num=sort()
print(f"numeros ordenados{num}")
num.sort(reverse=True)
print(f"descendente: " {num})

