monitoreo = True

while monitoreo:
    temperatura = float(input("Ingrese la temperatura en grados Celsius: "))
    match temperatura:
        case n if n > 250:
            print ("Alerta: Enfriamiento")
        case n if n < 180:
            print ("Alerta: Calentamiento")
        case _:
            print ("Temperatura optima")
    monitoreo = input("Desea continuar monitoreando la temperatura? (si/no): ").lower()
# use un booleano  para valdiar si se desea continuar monitoreando la temperatura
