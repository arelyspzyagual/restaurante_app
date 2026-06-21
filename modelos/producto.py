# ==========================================================
# Esta clase representa un producto (plato, bebida, postre, etc.)
# dentro del sistema de gestión del restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información correspondiente a un producto específico disponible
# en el menú del restaurante.
#
# Atributos:
# - nombre      : Nombre del producto.
# - precio      : Precio unitario del producto.
# - categoria   : Categoría del producto (Plato principal, Bebida, Postre, Entrada, etc.).
# - descripcion : Descripción breve del producto (opcional).
#
# Ejemplo de creación:
#
# producto1 = Producto(
#     "Encebollado",
#     3.50,
#     "Plato principal",
#     "Pescado fresco marinado con limón, cebolla y cilantro"
# )
# ==========================================================

class Producto:
    def __init__(self, nombre: str, precio: float, categoria: str, descripcion: str = ""):
        """
        Constructor de la clase Producto.
        Este método se ejecuta automáticamente cuando se crea
        un nuevo objeto Producto.
        
        Parámetros:
            nombre (str): Nombre del producto.
            precio (float): Precio unitario del producto.
            categoria (str): Categoría a la que pertenece el producto.
            descripcion (str, opcional): Descripción del producto.
        
        Los valores recibidos se almacenan dentro del objeto
        utilizando atributos de instancia.
        """
        # Almacena el nombre del producto
        self.nombre = nombre
        # Almacena el precio del producto
        self.precio = precio
        # Almacena la categoría del producto
        self.categoria = categoria
        # Almacena la descripción del producto
        self.descripcion = descripcion

    def mostrar_informacion(self):
        """
        Método para mostrar la información del producto.
        
        
        Retorna:
            str: Representación amigable del producto.
        
        Ejemplo:
            print(producto1)
        Salida:
            Encebollado (Plato principal) - $3.50
        """
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"

    def actualizar_precio(self, nuevo_precio: float):
        """
        Actualiza el precio del producto.
        
        Parámetros:
            nuevo_precio (float): Nuevo precio que se desea asignar.
        
        Retorna:
            None
        
        Ejemplo de salida:
            Precio de 'Encebollado' actualizado a $3.50
        """
        if nuevo_precio > 0:
            self.precio = nuevo_precio
            print(f"→ Precio de '{self.nombre}' actualizado a ${nuevo_precio:.2f}")