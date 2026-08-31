class Producto:
    """Representa un producto del supermercado"""
    def __init__(self, id_producto, nombre, precio, pais_origen, existencias):
        self.id = id_producto
        self.nombre = nombre
        self.precio = precio
        self.pais_origen = pais_origen
        self.existencias = existencias

    def __str__(self):
        return f"ID: {self.id} | {self.nombre} | ${self.precio:.3f} | Origen: {self.pais_origen} | Stock: {self.existencias}"


class Nodo:
    """Nodo de la lista doblemente enlazada"""
    def __init__(self, producto):
        self.producto = producto
        self.siguiente = None
        self.anterior = None


class ListaDobleProductos:
    """Lista doblemente enlazada de productos"""
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamaño = 0

    def esta_vacia(self):
        return self.cabeza is None

    def agregar_final(self, producto):
        """Ingresa un producto al final de la lista"""
        nuevo_nodo = Nodo(producto)
        if self.esta_vacia():
            self.cabeza = nuevo_nodo
            self.cola = nuevo_nodo
        else:
            nuevo_nodo.anterior = self.cola
            self.cola.siguiente = nuevo_nodo
            self.cola = nuevo_nodo
        self.tamaño += 1

    def eliminar_por_id(self, id_producto):
        """Elimina un producto de la lista dado su ID"""
        actual = self.cabeza
        while actual:
            if actual.producto.id == id_producto:
                if actual.anterior:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                self.tamaño -= 1
                print(f"Producto con ID {id_producto} eliminado")
                return True
            actual = actual.siguiente
        print(f"Producto con ID {id_producto} no encontrado")
        return False

    def buscar_por_id(self, id_producto):
        """Busca un producto por su ID"""
        actual = self.cabeza
        while actual:
            if actual.producto.id == id_producto:
                return actual.producto
            actual = actual.siguiente
        return None

    def generar_cola_reposicion(self):
        """Pasa de la lista doblemente enlazada a una cola con los productos en existencias 0"""
        cola_reposicion = ColaReposicion()
        actual = self.cabeza
        while actual:
            if actual.producto.existencias == 0:
                cola_reposicion.encolar(actual.producto)
            actual = actual.siguiente
        return cola_reposicion

    def generar_lista_frecuencia_paises(self):
        """Genera la lista de frecuencias por país de origen"""
        frecuencia = ListaFrecuenciaPaises()
        actual = self.cabeza
        while actual:
            frecuencia.registrar(actual.producto.pais_origen)
            actual = actual.siguiente
        return frecuencia

    def generar_reporte(self, nombre_archivo="reporte_supermercado.txt"):
        """Genera un archivo .txt con el total a recuperar hoy (precio x existencias)"""
        if self.esta_vacia():
            print("La lista esta vacia, no se puede generar el reporte")
            return 0

        total_general = 0.0
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write("REPORTE DE RECUPERACION - SUPERMERCADO\n")
            archivo.write("=" * 70 + "\n\n")

            actual = self.cabeza
            while actual:
                p = actual.producto
                subtotal = p.precio * p.existencias
                total_general += subtotal
                archivo.write(
                    f"ID: {p.id:<6} Nombre: {p.nombre:<20} "
                    f"Precio: ${p.precio:>10.2f}  Existencias: {p.existencias:>5}  "
                    f"Subtotal: ${subtotal:>12.2f}\n"
                )
                actual = actual.siguiente

            archivo.write("\n" + "=" * 70 + "\n")
            archivo.write(f"TOTAL A RECUPERAR HOY: ${total_general:,.2f}\n")

        print(f"Reporte generado exitosamente en '{nombre_archivo}'")
        print(f"Total a recuperar hoy: ${total_general:,.2f}")
        return total_general

    def mostrar_listaRecursiva(self, nodo=None, contador=1):
        """Muestra la lista de productos de manera recursiva"""
        if nodo is None and contador == 1:
            if self.esta_vacia():
                print("La lista está vacia")
                return
            nodo = self.cabeza
            print("\n=== LISTA DE PRODUCTOS ===")

        if nodo is None:
            print(f"Total de productos: {self.tamaño}\n")
            return

        print(f"{contador}. {nodo.producto}")
        self.mostrar_listaRecursiva(nodo.siguiente, contador + 1)

    # -------------------- Métodos interactivos (menú) --------------------

    def ingresar_producto_interactivo(self):
        try:
            id_producto = int(input("ID del producto: "))
            if self.buscar_por_id(id_producto):
                print(f"Ya existe un producto con el ID {id_producto}")
                return
            nombre = input("Nombre: ").strip()
            precio = float(input("Precio: "))
            pais_origen = input("Pais de origen: ").strip()
            existencias = int(input("Existencias: "))
            self.agregar_final(Producto(id_producto, nombre, precio, pais_origen, existencias))
            print("Producto agregado exitosamente")
        except ValueError:
            print("Datos invalidos")

    def eliminar_producto_interactivo(self):
        try:
            id_producto = int(input("ID del producto a eliminar: "))
            self.eliminar_por_id(id_producto)
        except ValueError:
            print("ID invalido")

    def buscar_producto_interactivo(self):
        try:
            id_producto = int(input("ID del producto a buscar: "))
            producto = self.buscar_por_id(id_producto)
            print(producto if producto else "Producto no encontrado")
        except ValueError:
            print("ID invalido")


class NodoCola:
    """Nodo de una cola simple (FIFO)"""
    def __init__(self, producto):
        self.producto = producto
        self.siguiente = None


class ColaReposicion:
    """Cola FIFO con los productos que hay que reponer (existencias en 0)"""
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamaño = 0

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, producto):
        nuevo_nodo = NodoCola(producto)
        if self.esta_vacia():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            self.final = nuevo_nodo
        self.tamaño += 1

    def mostrar(self):
        if self.esta_vacia():
            print("No hay productos pendientes de reposicion")
            return
        print("\n=== COLA DE REPOSICION (Lista de compras) ===")
        actual = self.frente
        contador = 1
        while actual:
            print(f"{contador}. {actual.producto}")
            actual = actual.siguiente
            contador += 1
        print(f"Total de productos a reponer: {self.tamaño}\n")


class NodoFrecuencia:
    """Nodo que representa un pais y cuantos productos vienen de el"""
    def __init__(self, pais):
        self.pais = pais
        self.contador = 1
        self.siguiente = None


class ListaFrecuenciaPaises:
    """Lista enlazada simple que cuenta productos por pais de origen"""
    def __init__(self):
        self.cabeza = None

    def registrar(self, pais):
        actual = self.cabeza
        while actual:
            if actual.pais.lower() == pais.lower():
                actual.contador += 1
                return
            actual = actual.siguiente
        nuevo_nodo = NodoFrecuencia(pais)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo

    def pais_mas_frecuente(self):
        if self.cabeza is None:
            return None, 0
        actual = self.cabeza
        pais_max, max_contador = actual.pais, actual.contador
        while actual:
            if actual.contador > max_contador:
                pais_max, max_contador = actual.pais, actual.contador
            actual = actual.siguiente
        return pais_max, max_contador

    def mostrar(self):
        if self.cabeza is None:
            print("No hay datos de paises registrados")
            return
        print("\n=== FRECUENCIA DE IMPORTACION POR PAIS ===")
        actual = self.cabeza
        while actual:
            print(f"{actual.pais}: {actual.contador} producto(s)")
            actual = actual.siguiente
        pais_max, contador_max = self.pais_mas_frecuente()
        print(f"\nPais del que mas se importa: {pais_max} ({contador_max} producto(s))\n")


def cargar_datos_iniciales(lista_productos):
    """Carga los productos de ejemplo (datos quemados) en la lista"""
    lista_productos.agregar_final(Producto(1, "Manzanas", 2.500, "Costa Rica", 50))
    lista_productos.agregar_final(Producto(2, "Bananas", 1.750, "Costa Rica", 100))
    lista_productos.agregar_final(Producto(3, "Leche", 3.200, "Costa Rica", 30))
    lista_productos.agregar_final(Producto(4, "Pan", 2.000, "Costa Rica", 45))
    lista_productos.agregar_final(Producto(5, "Queso", 5.500, "Argentina", 0))
    lista_productos.agregar_final(Producto(6, "Chocolate", 2.750, "Suiza", 0))
    lista_productos.agregar_final(Producto(7, "Café", 4.500, "Colombia", 25))
    lista_productos.agregar_final(Producto(8, "Huevos", 3.000, "Costa Rica", 80))


def mostrar_menu():
    print("""
========== MENU SUPERMERCADO ==========
1. Ingresar producto
2. Eliminar producto
3. Buscar producto
4. Generar cola de reposicion (existencias en 0)
5. Generar lista de frecuencia por pais
6. Generar reporte de recuperacion (.txt)
7. Mostrar lista de productos (recursivo)
0. Salir
========================================""")


def main():
    lista_productos = ListaDobleProductos()
    cargar_datos_iniciales(lista_productos)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        match opcion:
            case "1":
                lista_productos.ingresar_producto_interactivo()
            case "2":
                lista_productos.eliminar_producto_interactivo()
            case "3":
                lista_productos.buscar_producto_interactivo()
            case "4":
                cola = lista_productos.generar_cola_reposicion()
                cola.mostrar()
            case "5":
                frecuencia = lista_productos.generar_lista_frecuencia_paises()
                frecuencia.mostrar()
            case "6":
                lista_productos.generar_reporte()
            case "7":
                lista_productos.mostrar_listaRecursiva()
            case "0":
                print("Saliendo del sistema...")
                break
            case _:
                print("Opcion no valida, intente de nuevo")


if __name__ == "__main__":
    main()