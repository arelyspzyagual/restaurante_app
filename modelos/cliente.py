# ==========================================================
# Esta clase representa a un cliente dentro del sistema de
# gestión del restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información personal del cliente y su historial de pedidos.
#
# Atributos:
# - nombre    : Nombre completo del cliente.
# - telefono  : Número de teléfono de contacto.
# - email     : Correo electrónico del cliente (opcional).
# - pedidos   : Lista que almacena los productos que ha pedido.
#
# Ejemplo de creación:
#
# cliente1 = Cliente(
#     "Arelys Pezo",
#     "0967372905",
#     "arelyspezito18@gmail.com"
# )
# ==========================================================

class Cliente:
    def __init__(self, nombre: str, telefono: str, email: str = ""):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
        self.pedidos = [] 

    def __str__(self):
        if self.email:
            return f"{self.nombre} | Tel: {self.telefono} | {self.email}"
        else:
            return f"{self.nombre} | Tel: {self.telefono}"

    def mostrar_informacion(self):
        return str(self)

    def agregar_pedido(self, producto):
        self.pedidos.append(producto)
        print(f"Pedido agregado para {self.nombre}: {producto.nombre}")

    def mostrar_pedidos(self):
        print(f"\n--- Pedidos de {self.nombre} ---")
        if not self.pedidos:
            print(" Aún no ha realizado pedidos.")
        else:
            for producto in self.pedidos:
                print(f"• {producto.mostrar_informacion()}")