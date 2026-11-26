print ("--------------------\nHola vienbenido a LowCost Energy\n--------------------")

kwh = float(input("--------------------\nEscribe los kwh que has utilizado\n--------------------\n"))
Cstundkwh = 320.5
consumo = ("")
ajuste = 0

costoKwh = Cstundkwh * kwh

total = 0

match kwh:
    case n if n < 150:
        consumo = "bajo"
        ajuste = 0.05
        txtAjste = "Descuento"
        total = costoKwh * (1 - ajuste)
    case n if  150 <= n <= 350:
        consumo = "medio"
        ajuste = 0
        txtAjste = "Sin ajuste"
        total = costoKwh * (1 + ajuste)
    case n if  350 < n:
        consumo = "alto"
        ajuste = 0.12
        txtAjste = "Recargo"
        total = costoKwh * (1 + ajuste)

print(f"""                  
--------------------
Facturación
--------------------
kWh consumidos.......... {kwh}
Costo unidad kWh........ {Cstundkwh}
Categoria Consumo................. {consumo}
Costo kWh consumidos.... {costoKwh}
Ajuste ({txtAjste})........ {ajuste:.0%}
Total................... {total:.2f}
--------------------
""")

#para el que quiera leer casi no puedo hacer el formato del porcentaje creo que debo mejorar en Python jjj 
#Pdt: para hacerlo use f-string // no recordaba que eso existiera  (-_-)
#me parecio mejor match tneinedo encuenta que se andiadrian varios if o quedaria mas o menos asi: if n < 150: elif 150 <= n <= 350: else: pero me parecio mas limpio y ordenado el match
