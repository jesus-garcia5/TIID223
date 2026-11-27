class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


def imprimir_arbol(nodo, nivel=0, prefijo="Raíz: "):
    if nodo is not None:
        print("   " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel + 1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel + 1, "Derecha: ") 

valor_raiz = input("Ingresa el valor de la raíz: ")
raiz = Nodo(valor_raiz)

nodos = [raiz]
indice = 0

while True:
    actual = nodos[indice]

    print("\nNodo actual:", actual.valor)
    print("¿Qué deseas hacer?")
    print("(i) Agregar nodo izquierdo")
    print("(d) Agregar nodo derecho")
    print("(s) Siguiente nodo")
    print("(t) Terminar e imprimir árbol")

    opcion = input("Selecciona una opción: ").lower()

    if opcion == "i":
        if actual.izquierda is None:
            valor = input("Valor del nodo izquierdo: ")
            nuevo = Nodo(valor)
            actual.izquierda = nuevo
            nodos.append(nuevo)
        else:
            print("Ya existe un nodo izquierdo.")

    elif opcion == "d":
        if actual.derecha is None:
            valor = input("Valor del nodo derecho: ")
            nuevo = Nodo(valor)
            actual.derecha = nuevo
            nodos.append(nuevo)
        else:
            print("Ya existe un nodo derecho.")

    elif opcion == "s":
        if indice + 1 < len(nodos):
            indice += 1
        else:
            print("No hay más nodos. Agrega hijos o termina.")

    elif opcion == "t":
        break

    else:
        print("Opción no válida.")

print("\nÁRBOL BINARIO:")
imprimir_arbol(raiz)
        