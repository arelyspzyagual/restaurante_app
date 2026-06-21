# Sistema de Gestión de Restaurante - POO

Nombre: Arelys Dayana Pezo Yagual  

## Descripción del Sistema

Este proyecto es un sistema básico de gestión de restaurante.

El sistema permite:
Registrar productos (platos, bebidas, etc.)
Registrar clientes
Gestionar información básica del restaurante
Registrar pedidos de los clientes

## Estructura del Proyecto

restaurante_app/
├── modelos/
│   ├── producto.py      # Clase Producto
│   └── cliente.py       # Clase Cliente
├── servicios/
│   └── restaurante.py   # Clase Restaurante (gestión principal)
└── main.py              # Archivo principal de ejecución
## Explicación de la Estructura

modelos: Contiene las clases que representan las entidades principales (Producto y Cliente).
servicios: Contiene la clase que gestiona las operaciones del restaurante.
main.py: Es el punto de entrada del programa. Aquí se crean los objetos y se demuestra el funcionamiento del sistema.

## Reflexión
Aprendí que es muy importante organizar el código en módulos y carpetas (modelos y servicios). Esto hace que el programa sea más fácil de entender, mantener y modificar. Separar las responsabilidades ayuda mucho en proyectos de POO.