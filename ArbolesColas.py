from collections import deque


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


def leer_opcion(mensaje, validas):
    """Pide una opción hasta que el usuario escriba una válida."""
    while True:
        op = input(mensaje).strip().lower()
        if op in validas:
            return op
        print(f"  Opción no válida. Escribe una de: {', '.join(validas)}")


def leer_valor(mensaje):
    """Pide un valor que no esté vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("  El valor no puede estar vacío.")


def construir_arbol():
    raiz = Nodo(leer_valor("Valor de la raíz: "))
    cola = deque([raiz])          # nodos que todavía pueden recibir hijos

    while cola:
        actual = cola[0]          # el nodo que estamos trabajando
        print(f"\n--- Nodo actual: {actual.valor} ---")
        print(f"  Izquierdo: {actual.izq.valor if actual.izq else 'vacío'}")
        print(f"  Derecho:   {actual.der.valor if actual.der else 'vacío'}")
        print("  1) Agregar un hijo")
        print("  2) Pasar al siguiente nodo")
        print("  3) Terminar")
        op = leer_opcion("Elige: ", ["1", "2", "3"])

        if op == "1":
            if actual.izq and actual.der:
                print("  Este nodo ya tiene sus dos hijos. Pasa al siguiente.")
                continue
            lado = leer_opcion("¿Izquierda (i) o derecha (d)? ", ["i", "d"])
            if lado == "i" and actual.izq:
                print("  El hijo izquierdo ya existe.")
                continue
            if lado == "d" and actual.der:
                print("  El hijo derecho ya existe.")
                continue

            nuevo = Nodo(leer_valor("Valor del hijo: "))
            if lado == "i":
                actual.izq = nuevo
            else:
                actual.der = nuevo
            cola.append(nuevo)    # el hijo espera su turno en la cola

        elif op == "2":
            cola.popleft()        # terminamos con este nodo
            if not cola:
                print("\nYa no quedan nodos por visitar.")

        else:  # op == "3"
            break

    return raiz


def niveles(raiz):
    """Recorrido por niveles con cola."""
    resultado, cola = [], deque([raiz])
    while cola:
        tam = len(cola)
        nivel = []
        for _ in range(tam):
            nodo = cola.popleft()
            nivel.append(nodo.valor)
            if nodo.izq:
                cola.append(nodo.izq)
            if nodo.der:
                cola.append(nodo.der)
        resultado.append(nivel)
    return resultado


def dibujar(nodo, prefijo="", es_izq=None):
    """Dibuja el árbol en texto, de arriba hacia abajo."""
    if nodo is None:
        return
    if es_izq is None:
        print(nodo.valor)
        nuevo_prefijo = ""
    else:
        etiqueta = "(i) " if es_izq else "(d) "
        conector = "├── " if es_izq and nodo_hermano_derecho[id(nodo)] else "└── "
        print(prefijo + conector + etiqueta + str(nodo.valor))
        nuevo_prefijo = prefijo + ("│   " if conector == "├── " else "    ")
    dibujar(nodo.izq, nuevo_prefijo, True)
    dibujar(nodo.der, nuevo_prefijo, False)


nodo_hermano_derecho = {}


def marcar_hermanos(nodo):
    """Anota si cada hijo izquierdo tiene un hermano derecho (para el dibujo)."""
    if nodo is None:
        return
    if nodo.izq:
        nodo_hermano_derecho[id(nodo.izq)] = nodo.der is not None
        marcar_hermanos(nodo.izq)
    if nodo.der:
        nodo_hermano_derecho[id(nodo.der)] = False
        marcar_hermanos(nodo.der)


if __name__ == "__main__":
    arbol = construir_arbol()

    print("\n===== Árbol terminado =====")
    marcar_hermanos(arbol)
    dibujar(arbol)

    print("\nPor niveles:")
    for i, nivel in enumerate(niveles(arbol)):
        print(f"  Nivel {i}: {nivel}")