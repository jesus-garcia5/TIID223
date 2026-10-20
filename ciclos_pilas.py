
repetir = "si"

while repetir == "si":
    pila = []
    opcion = 0

    while opcion != 4:
        print("--menu---")
        print("1. insertar en pila")
        print("2. borrar en pila")
        print("3. listar pila")
        print("4. salir")

        opcion = int(input("elige una opcion: "))

        if opcion == 1:
            numero = int(input("ingresa un numero: "))
            pila.append(numero)
            print("numero agregado")

        elif opcion == 2:
            if len(pila) > 0:
                print("elemento eliminado:", pila.pop())
            else:
                print("la pila esta vacia")

        elif opcion == 3:
            print("pila actual:", pila)

        elif opcion == 4:
            print("saliendo del programa")

        else:
            print("opcion no valida")

    repetir = input("deseas ejecutar nuevamente? (si/no): ").lower()

print("programa terminado")
