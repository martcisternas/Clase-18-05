codigoDesc = "soyotaku"
sushiAnguila = 4800
cantAnguila = 0
sushiOtaku = 5000
cantOtaku = 0
sushiPikachu = 4500
cantPikachu = 0
sushiPulpo = 5200
cantPulpo = 0
descuento = 0
totalProd = 0
subtotal = 0
total = 0
while True:
    print("==== DELIVERY SUSHI ====")
    print("1. Pikachu Roll $4500")
    print("2. Otaku Roll $5000 ")
    print("3. Pulpo Venenoso Roll $5200 ")
    print("4. Anguila Eléctrica Roll $4800")
    print("5. Salir.")

    try:
        opcion = int(input("Ingrese que desea ordenar (1 a 4) o 5 para salir: "))
        if opcion < 1:
            print("ERROR!, ingrese una opcion valida!")
            continue
        elif opcion > 5:
            print("ERROR!, ingrese una opcion valida!")
    except ValueError:
        print("ERROR! Ingrese un caracter valido!")
        continue
    

    if opcion == 1:
        print("Se agrego un Pikachu Roll")
        subtotal = subtotal + sushiPikachu
        totalProd =+ 1 
        cantPikachu =+1
    elif opcion == 2:
        print("Se agrego un Otaku Roll")
        subtotal = subtotal + sushiOtaku
        totalProd =+1 
        cantOtaku =+1
    elif opcion == 3:
        print("Se agrego un Pulpo Venenoso Roll")
        subtotal = subtotal + sushiPulpo
        totalProd =+ 1
        cantPulpo =+1
    elif opcion == 4:
        print("Se agrego un Anguila Electrica Roll")
        subtotal = subtotal + sushiAnguila
        totalProd = +1
        cantAnguila =+1
    

    while True:
        print("¿Posee un codigo de descuento?")
        print("1. Si / 2. No")

        try:
            opdesc = int(input(""))
            if opdesc < 1:
                print("ERROR!, Ingrese una opcion valida!")
                continue
            elif opdesc > 2:
                print("ERROR!, Ingrese una opcion valida!")
                continue
        except ValueError:
            print("ERROR! Ingrese un caracter valido!")
            continue
        break

    if opdesc == 1:
       while True:
        
        trydesc = input("Ingrese codigo de descuento: ")
        if trydesc == codigoDesc:
            descuento = subtotal * 0.1
            print("codigo canjeado!")
            break
        else:
            print("codigo no valido!")
            intento = input("¿Desea volver a intentarlo? (s/x)").lower
            if intento == "s":
                continue
            elif intento == "x":
                break

    totalProd = cantAnguila + cantOtaku + cantPikachu + cantPulpo

    total = subtotal

    if opdesc == 2:
        print("*"*45)
        print(f"TOTAL PRODUCTOS: {totalProd}")
        print("*"*45)
        print(f"Pikachu Roll: {cantPikachu}")
        print(f"Otaku Roll: {cantOtaku}")
        print(f"Pulpo Venenoso Roll: {cantPulpo}")
        print(f"Anguila Electrica Roll: {cantAnguila}")
        print("*"*45)
        print("Subtotal a pagar: ",subtotal)
        print("Descuento por codigo: ", descuento)
        print("Total: $",total)    

    if opcion == 5:
        print("Fin del proceso.")
        break

    print("Holaaa")