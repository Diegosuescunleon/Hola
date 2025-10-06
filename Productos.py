productos=[
    {"nombre":"Manzana","categoria":"frutas","valor":500},
    {"nombre":"Pera","categoria":"frutas","valor":200},
    {"nombre":"Pan rollo","categoria":"pam","valor":500},
    {"nombre":"Guineo","categoria":"frutas","valor":500},
    {"nombre":"zanahoria","categoria":"Verdura","valor":500},
    {"nombre":"Espinaca","categoria":"Verdura","valor":500}
]

#agrupar productos por categoria

agrupados ={}
for producto in productos:
    cat=producto["categoria"]
    if cat not in agrupados:
        agrupados[cat]=[]
    agrupados[cat].append([producto["nombre"], producto["valor"]])

print(agrupados)