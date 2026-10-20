repetir = "si"

while repetir == "si":
    cola = []
    opcion = 0

    while opcion != 4:
        print("--menu ---")
        print("1. insertar en cola")
        print("2. borrar en cola")
        print("3. listar cola")
        print("4. salir")

        opcion = int(input("elige una opcion: "))

        if opcion == 1:
            numero = int(input("ingresa un numero: "))
            cola.append(numero)
            print("numero agregado")

        elif opcion == 2:
            if len(cola) > 0:
                print("elemento eliminado:", cola.pop(0))
            else:
                print("la cola esta vacia")

        elif opcion == 3:
            print("cola actual:", cola)

        elif opcion == 4:
            print("saliendo del programa")

        else:
            print("opcion no valida")

    repetir = input("deseas ejecutar nuevamente? (si/no): ").lower()

print("programa terminado")
