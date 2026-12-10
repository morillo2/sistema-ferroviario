from collections import deque
import heapq

class Vagon:
    def __init__(self, numero, peso):
        self.numero = numero
        self.peso = peso
        self.anterior = None
        self.siguiente = None

class Tren:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.historial = []

    def enlazar(self, vagon):
        if vagon.anterior:
            vagon.anterior.siguiente = vagon
        else:
            self.cabeza = vagon
        if vagon.siguiente:
            vagon.siguiente.anterior = vagon
        else:
            self.cola = vagon

    def desenlazar(self, vagon):
        if vagon.anterior:
            vagon.anterior.siguiente = vagon.siguiente
        else:
            self.cabeza = vagon.siguiente
            if vagon.siguiente:
                vagon.siguiente.anterior = vagon.anterior
            else:
                self.cola = vagon.anterior

    def agregar(self, numero, peso):
        nuevo = Vagon(numero, peso)
        nuevo.anterior = self.cola
        self.enlazar(nuevo)
        self.historial.append(("agregar", nuevo))

    def retirar(self, numero):
        actual = self.cabeza
        while actual and actual.numero != numero:
            actual = actual.siguiente
        if actual is None:
            print(f"El vagon {numero} no existe")
            return

        self.desenlazar(actual)
        self.historial.append(("retirar", actual))
        print(f"Vagon {numero} eliminado con exito")

    def deshacer(self):
        if not self.historial:
            print("No hay maniobras para deshacer")
            return

        maniobra, vagon = self.historial.pop()
        if maniobra == "agregar":
            self.desenlazar(vagon)
        else:
            self.enlazar(vagon)
        print(f"Deshecho: {maniobra} vagon {vagon.numero}")

    def mostrar(self):
        actual = self.cabeza
        while actual:
            print(f"Vagon {actual.numero}: {actual.peso} toneladas")
            actual = actual.siguiente

class ColaCarga:
    def __init__(self):
        self.trenes = deque()

    def llegar(self, nombre):
        self.trenes.append(nombre)
        print(f"{nombre} llego la fila")

    def cargar(self):
        if not self.trenes:
            print("No hay trenes esperando")
            return
        nombre = self.trenes.popleft()
        print(f"{nombre} pasa a cargar")

    def mostrar(self):
        print("En espera:", list(self.trenes))

class RedFerroviaria:
    def __init__(self):
        self.vias = {}

    def agregar_via(self, estacion_a, estacion_b, km):
        self.vias.setdefault(estacion_a, {}) [estacion_b] = km
        self.vias.setdefault(estacion_b, {}) [estacion_a] = km

    def mostrar_rutas(self):
        for estacion, vecinos in self.vias.items():
            print(estacion, "->", vecinos)

    def ruta_corta(self, origen, destino):
        if origen not in self.vias or destino not in self.vias:
            print("La estacion no existe")
            return
        pendientes = [(0, origen, [origen])]
        visitadas = set()
        while pendientes:
            km, actual, camino = heapq.heappop(pendientes)
            if actual == destino:
                print(" -> ".join(camino), f"({km} km)")
                return
            if actual in visitadas:
                continue
            visitadas.add(actual)
            for vecino, distancia in self.vias[actual].items():
                heapq.heappush(pendientes, (km + distancia, vecino, camino + [vecino]))
        print("No hay ruta")

def obtener_vagones(tren):
    lista = []
    actual = tren.cabeza
    while actual:
        lista.append(actual)
        actual = actual.siguiente
    return lista

def merge_sort(lista, clave):
    if len(lista) <= 1:
        return lista 
    medio = len(lista) // 2
    izquierdo = merge_sort(lista[:medio], clave)
    derecho = merge_sort(lista[medio:], clave)
    resultado = []
    i = j = 0

    while i < len(izquierdo) and j < len(derecho):
        if clave(izquierdo[i]) <= clave (derecho[j]):
            resultado.append(izquierdo[i])
            i += 1
        else:
            resultado.append(derecho[j])
            j += 1
    return resultado + izquierdo[i:] + derecho[j:]

def busqueda_binaria(tren, numero):
    lista = merge_sort(obtener_vagones(tren), lambda v: v.numero)
    inicio, fin = 0, len(lista) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if lista[medio].numero == numero:
            print(f"Encontrado vagon {numero}: {lista[medio].peso} toneladas")
            return
        if lista[medio].numero < numero:
            inicio = medio + 1
        else:
            fin = medio - 1
    print(f"El vagon {numero} no existe")
        
                        
                        
def pedir_numero(mensaje):
    while True:
        texto = input(mensaje)
        if texto.isdecimal():
            return int(texto)
        print("Escribe un número entero")

tren = Tren()
cola = ColaCarga()
red = RedFerroviaria()
red.agregar_via("Mina norte", "Cruce", 10)
red.agregar_via("Mina sur", "Cruce", 7)
red.agregar_via("Cruce", "Planta", 15)
red.agregar_via("Mina norte", "Planta", 30)

while True:
    print("""
1. Agregar vagon     2. Retirar vagon
3. Deshacer          4. Mostrar vagones
5. Buscar vagon      6. Ordenar por peso
7. Llega un tren     8. Cargar tren
9. Ver fila         10. Ver rutas
11. Ruta mas corta   0. Salir""")
    op = input("Opcion: ")

    if op == "1":
        n = pedir_numero("Numero: ")
        if any(v.numero == n for v in obtener_vagones(tren)):
            print("Ese vagon ya existe")
        else:
            tren.agregar(n, pedir_numero("Peso en toneladas: "))
    elif op == "2":
        tren.retirar(pedir_numero("Numero: "))
    elif op == "3":
        tren.deshacer()
    elif op == "4":
        tren.mostrar()
    elif op == "5":
        busqueda_binaria(tren, pedir_numero("Numero: "))
    elif op == "6":
        for v in merge_sort(obtener_vagones(tren), lambda v: v.peso):
            print(v.numero, v.peso)
    elif op == "7":
        cola.llegar(input("Nombre del tren: "))
    elif op == "8":
        cola.cargar()
    elif op == "9":
        cola.mostrar()
    elif op == "10":
        red.mostrar_rutas()
    elif op == "11":
        red.ruta_corta(input("Origen: "), input("Destino: "))
    elif op == "0":
        break
    else:
        print("Opcion no valida")