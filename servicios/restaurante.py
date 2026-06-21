# ==========================================================
# Esta clase representa el restaurante y es la encargada de
# administrar los productos y los clientes.
#
# Su función principal es almacenar, organizar y mostrar
# la información de los productos y clientes registrados.
#
# El restaurante utiliza listas para guardar múltiples
# objetos creados a partir de las clases Producto y Cliente.
#
# Atributos:
# - nombre     : Nombre del restaurante.
# - productos  : Lista que almacena los objetos Producto.
# - clientes   : Lista que almacena los objetos Cliente.
#
# Ejemplo de creación:
#
# restaurante = Restaurante("La Esquina Sabrosa")
# ==========================================================

class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto agregado: {producto.nombre}")

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        print(f"Cliente registrado: {cliente.nombre}")

    def mostrar_productos(self):
        print(f"\n=== PRODUCTOS EN {self.nombre.upper()} ===")
        if not self.productos:
            print(" No hay productos registrados aún.")
        else:
            for producto in self.productos:
                print(producto.mostrar_informacion())   # ← Esta es la corrección

    def mostrar_clientes(self):
        print(f"\n=== CLIENTES REGISTRADOS EN {self.nombre.upper()} ===")
        if not self.clientes:
            print(" No hay clientes registrados aún.")
        else:
            for cliente in self.clientes:
                print(cliente.mostrar_informacion())