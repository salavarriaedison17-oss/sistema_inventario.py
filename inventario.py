# ------------------------------
# CLASE PRODUCTO: Representa un artículo del inventario
# ------------------------------
class Producto:
    """
    Clase que define las características y comportamientos de un producto en el inventario.
    Atributos: id_producto (int), nombre (str), cantidad (int), precio (float)
    Métodos: __str__, to_linea (para guardar en archivo), from_linea (para cargar desde archivo)
    """
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id_producto = id_producto  # Identificador único del producto
        self.nombre = nombre            # Nombre descriptivo del producto
        self.cantidad = cantidad        # Cantidad disponible en stock
        self.precio = precio            # Precio unitario del producto

    def __str__(self):
        """Devuelve una representación legible del producto para el usuario"""
        return f"ID: {self.id_producto} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"

    def to_linea(self):
        """Convierte el objeto Producto a una línea de texto para almacenar en archivo"""
        return f"{self.id_producto},{self.nombre},{self.cantidad},{self.precio}\n"

    @classmethod
    def from_linea(cls, linea):
        """
        Método de clase para crear un objeto Producto desde una línea de texto del archivo.
        Maneja errores de formato en las líneas del archivo.
        """
        linea_limpia = linea.strip()  # Eliminar espacios y saltos de línea
        if not linea_limpia:  # Ignorar líneas vacías
            return None
        
        try:
            # Dividir la línea por comas y convertir a tipos de datos correspondientes
            id_prod, nombre, cantidad, precio = linea_limpia.split(',')
            return cls(
                id_producto=int(id_prod),
                nombre=nombre,
                cantidad=int(cantidad),
                precio=float(precio)
            )
        except IndexError:
            print(f"\n Advertencia: Línea con formato incorrecto (faltan datos): {linea_limpia}")
            return None
        except ValueError:
            print(f"\n Advertencia: Datos inválidos en la línea: {linea_limpia}")
            return None


# ------------------------------
# CLASE INVENTARIO: Gestiona productos y persistencia en archivo
# ------------------------------
class Inventario:
    """
    Clase que gestiona el conjunto de productos, con persistencia en archivo de texto.
    Atributos: nombre_archivo (str), productos (lista de objetos Producto)
    Métodos: cargar_inventario, guardar_inventario, agregar_producto, actualizar_producto, eliminar_producto, mostrar_inventario
    """
    def __init__(self, nombre_archivo="inventario.txt"):
        self.nombre_archivo = nombre_archivo  # Nombre del archivo de almacenamiento
        self.productos = []  # Lista para almacenar objetos Producto
        self.cargar_inventario()  # Cargar datos al iniciar la clase


    def cargar_inventario(self):
        """
        Carga los productos desde el archivo de texto al iniciar el programa.
        Maneja excepciones por archivo no encontrado, permisos y errores inesperados.
        """
        try:
            with open(self.nombre_archivo, 'r', encoding='utf-8') as archivo:
                for linea in archivo:
                    producto = Producto.from_linea(linea)
                    if producto:
                        self.productos.append(producto)
            print(f"\n Inventario cargado exitosamente desde '{self.nombre_archivo}'")

        except FileNotFoundError:
            print(f"\n Archivo '{self.nombre_archivo}' no encontrado. Se creará automáticamente al guardar cambios.")

        except PermissionError:
            print(f"\n Error: No se tienen permisos para leer el archivo '{self.nombre_archivo}'")

        except Exception as e:
            print(f"\n Error inesperado al cargar el inventario: {type(e).__name__} - {str(e)}")


    def guardar_inventario(self):
        """
        Guarda todos los productos del inventario en el archivo de texto.
        Asegura que el archivo se cierre automáticamente con el bloque 'with'.
        """
        try:
            with open(self.nombre_archivo, 'w', encoding='utf-8') as archivo:
                for producto in self.productos:
                    archivo.write(producto.to_linea())
            return True

        except PermissionError:
            print(f"\n Error: No se tienen permisos para escribir en '{self.nombre_archivo}'")
            return False

        except Exception as e:
            print(f"\n Error inesperado al guardar el inventario: {type(e).__name__} - {str(e)}")
            return False


    def agregar_producto(self, nuevo_producto):
        """Agrega un nuevo producto al inventario y guarda cambios en el archivo"""
        # Verificar si el ID ya existe
        for prod in self.productos:
            if prod.id_producto == nuevo_producto.id_producto:
                print(f"\n Error: El ID {nuevo_producto.id_producto} ya está registrado")
                return False
        
        # Agregar producto y guardar
        self.productos.append(nuevo_producto)
        if self.guardar_inventario():
            print(f"\n Producto '{nuevo_producto.nombre}' agregado exitosamente al inventario")
            return True
        return False


    def actualizar_producto(self, id_prod, nueva_cantidad=None, nuevo_precio=None):
        """Actualiza la cantidad o precio de un producto existente"""
        for prod in self.productos:
            if prod.id_producto == id_prod:
                # Actualizar campos solo si se proporcionan nuevos valores
                if nueva_cantidad is not None:
                    prod.cantidad = nueva_cantidad
                if nuevo_precio is not None:
                    prod.precio = nuevo_precio
                
                if self.guardar_inventario():
                    print(f"\n Producto ID {id_prod} actualizado exitosamente")
                    return True
                return False
        
        print(f"\n Error: Producto con ID {id_prod} no encontrado")
        return False


    def eliminar_producto(self, id_prod):
        """Elimina un producto del inventario por su ID"""
        for i, prod in enumerate(self.productos):
            if prod.id_producto == id_prod:
                producto_eliminado = self.productos.pop(i)
                if self.guardar_inventario():
                    print(f"\n Producto '{producto_eliminado.nombre}' (ID {id_prod}) eliminado exitosamente")
                    return True
                return False
        
        print(f"\n Error: Producto con ID {id_prod} no encontrado")
        return False


    def mostrar_inventario(self):
        """Muestra todos los productos del inventario en consola"""
        if not self.productos:
            print("\n El inventario se encuentra vacío")
            return
        
        print("\n" + "-"*60)
        print(" LISTA DE PRODUCTOS EN EL INVENTARIO")
        print("-"*60)
        for prod in self.productos:
            print(prod)
        print("-"*60 + "\n")


# ------------------------------
# INTERFAZ DE USUARIO EN CONSOLA
# ------------------------------
def interfaz_usuario():
    """Función que muestra el menú de opciones y gestiona la interacción con el usuario"""
    print("="*50)
    print("  SISTEMA DE GESTIÓN DE INVENTARIOS ")
    print("="*50)
    
    # Inicializar el inventario (carga automática desde archivo)
    inventario = Inventario()

    while True:
        print("\n--- MENÚ DE OPCIONES ---")
        print("1. Agregar nuevo producto")
        print("2. Actualizar producto existente")
        print("3. Eliminar producto")
        print("4. Mostrar inventario completo")
        print("5. Salir del sistema")
        
        try:
            opcion = int(input("\nSelecciona una opción (1-5): "))

            if opcion == 1:
                # Agregar nuevo producto
                print("\n AGREGAR NUEVO PRODUCTO")
                id_prod = int(input("Ingresa ID del producto: "))
                nombre = input("Ingresa nombre del producto: ")
                cantidad = int(input("Ingresa cantidad en stock: "))
                precio = float(input("Ingresa precio unitario: "))
                nuevo_prod = Producto(id_prod, nombre, cantidad, precio)
                inventario.agregar_producto(nuevo_prod)

            elif opcion == 2:
                # Actualizar producto
                print("\n  ACTUALIZAR PRODUCTO")
                id_prod = int(input("Ingresa ID del producto a actualizar: "))
                print("\nDeja el campo vacío si no deseas modificarlo")
                cant_input = input("Nueva cantidad: ")
                prec_input = input("Nuevo precio: ")
                
                nueva_cant = int(cant_input) if cant_input.strip() else None
                nuevo_prec = float(prec_input) if prec_input.strip() else None
                
                inventario.actualizar_producto(id_prod, nueva_cant, nuevo_prec)

            elif opcion == 3:
                # Eliminar producto
                print("\n  ELIMINAR PRODUCTO")
                id_prod = int(input("Ingresa ID del producto a eliminar: "))
                inventario.eliminar_producto(id_prod)

            elif opcion == 4:
                # Mostrar inventario
                inventario.mostrar_inventario()

            elif opcion == 5:
                # Salir del sistema
                print("\n ¡Gracias por usar el sistema! Inventario guardado correctamente.")
                break

            else:
                print("\n Opción no válida. Por favor, elige un número entre 1 y 5.")

        except ValueError:
            print("\n Error: Ingresa solo números en los campos correspondientes.")
        except Exception as e:
            print(f"\n Error inesperado: {type(e).__name__} - {str(e)}")


# ------------------------------
# EJECUCIÓN PRINCIPAL DEL PROGRAMA
# ------------------------------
if __name__ == "__main__":
    interfaz_usuario()