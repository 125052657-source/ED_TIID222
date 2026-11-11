def pedir_numero():
    while True:
        texto = input("Ingresa un número: ")
        try:
            return float(texto) if "." in texto else int(texto)
        except ValueError:
            print("Valor inválido. Intenta de nuevo.")


def insertar(pila):
    numero = pedir_numero()
    
    #Entra en la cima de la pila
    pila.append(numero)
    print(f"Se agregó {numero} a la pila.")


def borrar(pila):
    if len(pila) == 0:
        print("La pila está vacía, no hay nada que quitar.")
    else:
        
        #Sale el último que entró (la cima)
        sacado = pila.pop()
        print(f"Se quitó {sacado} de la pila.")


def listar(pila):
    if len(pila) == 0:
        print("La pila está vacía.")
    else:
        print("Cima -> ", end="")
        for elemento in reversed(pila):
            print(f"[{elemento}]", end=" ")
        print("<- Base")


def menu_pila():
    pila = []
    opcion = ""
    while opcion != "4":
        print("\n--- MENÚ PILA ---")
        print("1. Insertar pila")
        print("2. Borrar en pila")
        print("3. Listar pila")
        print("4. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            insertar(pila)
        elif opcion == "2":
            borrar(pila)
        elif opcion == "3":
            listar(pila)
        elif opcion == "4":
            print("Saliendo del menú...")
        else:
            print("Opción no válida. Elige del 1 al 4.")


def main():
    while True:
        menu_pila()
        repetir = input("\n¿Desea ejecutar nuevamente el programa? (s/n): ").strip().lower()
        if repetir != "s":
            print("Fin del programa.")
            break


if __name__ == "__main__":
    main()




    