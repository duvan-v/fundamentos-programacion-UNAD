Tipo = [1, 2, 3, 4, 5]
Tamaño = ["Pequeña", "Mediana", "Larga", "Familiar", "ExtraFamiliar"]
Porciones = [2, 4, 6, 8, 12]
Precios = [10000, 15000, 20000, 25000, 35000]

PorcionesTotal = 0
CostoTotalVentas = 0
TotalPizzasTipo = [0, 0, 0, 0, 0]

Clientes = int(input("Ingrese el número de clientes que desea facturar:\n"))

for Clientes in range (1, Clientes +1):
        print ("--------------------\n bienvenido cliente n° ", Clientes, "\n--------------------")
        CantPizzas = int (input("--------------------\nCuantas Pizzas deseas?\n--------------------\n"))
        PrecioTotalCliente = 0
        PorcionesTotalCliente = 0

        for i in range (len(Tipo)):
            print(f"{Tipo[i]}. {Tamaño[i]} - Porciones: {Porciones[i]} - Precio: {Precios[i]}")
        
        print ("vas a comprar: ", CantPizzas, " pizzas")

        if CantPizzas > 0:
            while CantPizzas > 0:
                opcionMenu = int(input(f"--------------------\nQue tipo de pizza deseas? (falta elegir: {CantPizzas})\n--------------------\n"))

                def opcionCase(opcionMenu):
                    index = opcionMenu - 1
                    print ("--------------------\nHas elegido la pizza ",Tamaño[index], ", Las porciones son: ",Porciones[index], "El precio es: ",Precios[index],"\n--------------------")
                    global PrecioTotalCliente
                    global PorcionesTotalCliente
                    PrecioTotalCliente += Precios[index]
                    PorcionesTotalCliente += Porciones[index]
                    TotalPizzasTipo[index] += 1

                match opcionMenu:
                    case 1:
                        opcionCase(1)
                    case 2:
                        opcionCase(2)
                    case 3:
                        opcionCase(3)
                    case 4:
                        opcionCase(4)
                    case 5:
                        opcionCase(5)
                    case _:
                        print ("--------------------\nOpción no válida debe ser una de las opciones disponibles\n--------------------")
                        break
                CantPizzas -= 1
        else:
           print ("--------------------\nNo se puede facturar 0 o menos pizzas\n--------------------")

        print ("--------------------\nResumen de Ventas de", Clientes," Clientes\n--------------------")
        for i in range (len(Tipo)):
            print(f"{Tipo[i]}. {Tamaño[i]} - Porciones vendidas: {Porciones[i] * TotalPizzasTipo[i]} - Total vendido: {Precios[i] * TotalPizzasTipo[i]} - Pizzas vendidas: {TotalPizzasTipo[i]}")

        PorcionesTotal += PorcionesTotalCliente
        CostoTotalVentas += PrecioTotalCliente

        print ("--------------------\nResumen de Ventas de", Clientes," Clientes\n--------------------")
        print(f"Valor total ventas: {CostoTotalVentas}, Total de porciones vendidas: {PorcionesTotal}")

# tal vez luego me inspire y cree una clase para la suma de precios y porciones por cliente, pero por ahora lo dejo así, ya que no es necesario para la tarea
# mirando se puede cr4ear una clase para cada cliente y que tenga como atributos el precio total y las porciones totales solo es custion de restar un digito a una varibel (seleccion -= opcionMenu) para el index de cada lista jjj
# me canse de cambiar cada caso eleji hacer la funcion opcionCase() para que haga todo el trabajo y solo le pase el numero de la opcion que eligio el cliente, ya que si no me iba a pegar un tiro si seguia cambiando cada caso (-_-)
#fueron 4h hciendo esto reocrdadndo python y revisando l;a pagina de W3schools para usar python (°-°)