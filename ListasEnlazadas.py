#Clase que reprecenta un Nodo 
class Nodo:

    def __init__(self, numero):
        #Estructura de un nodo []
        self.numero = numero 

        self.siguiente = None

#Clase que va a administrar todos los nodos de las listas enlazadas
class ListaEnlazada:
 
    def __init__(self):

        self.cabeza = None

    #Metodo para insertar un nodo al inicio de la lista
    def Insertar_Nodo_al_Inicio(self, numero):

        #Crear un nuevo nodo con el numero recibido 
        nuevo_nodo = Nodo(numero)

        #Comprobar si la lista besta basia
        if(self.cabeza is None):

            #Vamos a pasar el nuevo nodo en nuestra cabeza 
            self.cabeza = Nodo(numero)

            return
        #Si la lista ya tenia nodos, el nuevo nodo apunta al que era la cabeza 
        nuevo_nodo.siguiente = self.cabeza


        #Actualizar nuestra cabeza para que apiunte al nuevo nodo
        self.cabeza = nuevo_nodo

    def Insertar_Nodo_al_final(self, numero):

        #Crear el nodo con el nuemro que resibe
        nuevo_nodo = Nodo(numero)

        #Comprobar si la lista esta basia 
        if(self.cabeza == None):

            #Si la lista esta vacia, el nuevo nodo será el primero (cabeza)
            self.cabeza = nuevo_nodo

            return

        #Referencia temporal al primer nodo
        actual = self. cabeza

        #Avanzar mientras exista un nodo sigueinet (Actual.siguiente)
        while(actual.siguiente):

            #Mi actual ahora pasa a ser mi actual.siguiente
            actual = actual.siguiente

        #Cuando ya no ay un Actual.siguiente es ahi cuando conecta el nuevo nodo
        actual.siguiente = nuevo_nodo

    #Metodo para imprimir nuestra lista enlazada
    def Imprimir_ListaEnlazada(self):

        actual = self.cabeza 

        while(actual):

            #Con esta linea imprimimos nuestra lista son saltos de linea 
            print(actual.numero, " -> ", end=" ")

            #Avanzamos al siguiente nodo y ahora ese será el actual
            actual = actual.siguiente
        
        #Si no apunta a None
        print("None")


Mi_lista = ListaEnlazada()
Mi_lista.Insertar_Nodo_al_Inicio(2)
Mi_lista.Insertar_Nodo_al_Inicio(1)
Mi_lista.Insertar_Nodo_al_final(56)
Mi_lista.Imprimir_ListaEnlazada()

