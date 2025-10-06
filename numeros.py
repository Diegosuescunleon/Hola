a = 0
b=1
c=2
d=[0,1,2]
e= ["pera", "uva","manzana"]
f=[2.5,3,4,5]
print(e)
print(e[1])

e.append("uva")
print(e)

e.remove("uva")
print(e)

e.append("mango")
print(e)

print(len(e))

for elemento in e:
    print(elemento)