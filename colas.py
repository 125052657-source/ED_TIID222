def pedir_numero():
    while True:
        texto = input("Ingresa un número: ")
        try:
            return float(texto) if "." in texto else int(texto)
        except ValueError:
            print("Valor inválido. Intenta de nuevo.")


def insertar(cola):
    numero = pedir_numero()
    
    #Entra al final de la cola
    cola.append(numero) 
    print(f"Se insertó {numero} en la cola.")


def borrar(cola):
    if len(cola) == 0:
        print("La cola está vacía, no hay nada que borrar.")
    else:
        
        #Sale el primero de la cola
        sacado = cola.pop(0)
        print(f"Se sacó {sacado} de la cola.")


def listar(cola):
    if len(cola) == 0:
        print("La cola está vacía.")
    else:
        print("Frente -> ", end="")
        for elemento in cola:
            print(f"[{elemento}]", end=" ")
        print("<- Final")


def menu_cola():
    cola = []
    opcion = ""
    while opcion != "4":
        print("\n--- MENÚ COLA ---")
        print("1. Insertar cola")
        print("2. Borrar en cola")
        print("3. Listar cola")
        print("4. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            insertar(cola)
        elif opcion == "2":
            borrar(cola)
        elif opcion == "3":
            listar(cola)
        elif opcion == "4":
            print("Saliendo del menú...")
        else:
            print("Opción no válida. Elige del 1 al 4.")


def main():
    while True:
        menu_cola()
        repetir = input("\n¿Desea ejecutar nuevamente el programa? (s/n): ").strip().lower()
        if repetir != "s":
            print("Fin del programa.")
            break


if __name__ == "__main__":
    main()



    