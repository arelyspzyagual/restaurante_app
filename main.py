# ==========================================================
# main.py - Punto de entrada del sistema de gestión de restaurante
# ==========================================================
# Este archivo demuestra el funcionamiento del sistema creando
# objetos y ejecutando los métodos principales.
# ==========================================================

# Importaciones
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")
    print("La Esquina Sabrosa\n")
    
    # Crear el restaurante
    restaurante = Restaurante("La Esquina Sabrosa")
    
    # Crear productos
    print("--- Creando productos ---")
    p1 = Producto("Encebollado", 3.50, "Plato principal", 
                 "Pescado con cebolla y limón")
    p2 = Producto("Ceviche", 4.00, "Entrada", 
                 "Pescado fresco con limón")
    p3 = Producto("Jugo de Naranja", 1.50, "Bebida")
    
    restaurante.agregar_producto(p1)
    restaurante.agregar_producto(p2)
    restaurante.agregar_producto(p3)
    
    # Crear clientes
    print("\n--- Registrando clientes ---")
    c1 = Cliente("Arelys Pezo", "0967372905", "arelyspezito18@gmail.com")
    c2 = Cliente("Juan Pérez", "0991234567")
    
    restaurante.agregar_cliente(c1)
    restaurante.agregar_cliente(c2)
    
    # Mostrar información
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()
    
    # Demostrar pedidos
    print("\n--- Demostración de pedidos ---")
    c1.agregar_pedido(p1)
    c1.agregar_pedido(p3)
    c1.mostrar_pedidos()
    
    # Actualizar precio
    print("\n--- Actualizando precio ---")
    p1.actualizar_precio(3.75)
    
    restaurante.mostrar_productos()
    
    print("\n¡Demostración completada correctamente!")

# Ejecutar el programa
if __name__ == "__main__":
    main()