# Sistema Básico de Gestión de Restaurante — Programación Orientada a Objetos (Semana 4)

**Estudiante:** Carlos Chila

## Descripción del sistema

Se desarrolló un sistema básico de gestión de un restaurante aplicando Programación Orientada a Objetos (POO) en Python. El sistema representa tres entidades centrales:

- **Producto:** un plato, bebida o postre disponible en el menú, con su código, nombre, categoría, precio y estado de disponibilidad.
- **Cliente:** una persona que visita el restaurante, con su identificación, nombre, teléfono, mesa asignada y número de visitas.
- **Restaurante (servicio):** administra las listas de productos y clientes, permite registrar objetos, buscar productos y mostrar reportes en consola.

El objetivo del proyecto no es ofrecer una aplicación con menús interactivos, sino demostrar la organización del código en módulos, el uso de clases, objetos, constructores, atributos, métodos, el método especial `__str__()` y las importaciones entre archivos.

## Estructura del proyecto

```
repositorio/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py      # Clase Producto (entidad del menú)
│   │   └── cliente.py        # Clase Cliente (persona que visita el local)
│   ├── servicios/
│   │   └── restaurante.py    # Clase Restaurante (gestiona productos y clientes)
│   └── main.py               # Punto de arranque: crea objetos y ejecuta el sistema
└── README.md
```

### Responsabilidad de cada archivo

| Archivo | Capa | Responsabilidad |
|---|---|---|
| `modelos/producto.py` | Modelos | Define la clase `Producto` con sus atributos, métodos y `__str__()`. |
| `modelos/cliente.py` | Modelos | Define la clase `Cliente` con sus atributos, métodos y `__str__()`. |
| `servicios/restaurante.py` | Servicios | Define la clase `Restaurante`, que almacena y gestiona las colecciones de productos y clientes. |
| `main.py` | Principal | Importa las clases, crea los objetos, los agrega al servicio y muestra la información en consola. |

## Clases, atributos y métodos principales

### `Producto` (`modelos/producto.py`)
- **Atributos:** `codigo`, `nombre`, `categoria`, `precio`, `disponible`.
- **Métodos:** `cambiar_disponibilidad()`, `mostrar_info()`, `__str__()`.

### `Cliente` (`modelos/cliente.py`)
- **Atributos:** `identificacion`, `nombre`, `telefono`, `mesa`, `visitas`.
- **Métodos:** `asignar_mesa()`, `registrar_visita()`, `__str__()`.

### `Restaurante` (`servicios/restaurante.py`)
- **Atributos:** `nombre`, `direccion`, `productos`, `clientes`.
- **Métodos:** `agregar_producto()`, `agregar_cliente()`, `buscar_producto()`, `mostrar_productos()`, `mostrar_clientes()`, `__str__()`.

## Ejecución del programa

Desde la carpeta `restaurante_app`:

```bash
python main.py
```

La salida muestra el resumen del restaurante, el menú de productos, el listado de clientes registrados y un ejemplo de búsqueda de un producto por código.

## Reflexión: importancia de modularizar el software y separar responsabilidades

Organizar un proyecto en módulos —carpeta de modelos, carpeta de servicios y archivo principal— permite que cada archivo cumpla una sola responsabilidad: las clases de modelos representan los datos y comportamientos de las entidades, la capa de servicios se encarga de la gestión y las operaciones del sistema, y `main.py` solo coordina la ejecución. Esta separación hace que el código sea más fácil de leer, de depurar y de mantener: si se requiere modificar la clase `Producto`, el cambio se concentra en `producto.py` sin afectar directamente al resto del proyecto. Además, el uso de importaciones permite que los archivos se comuniquen entre sí sin duplicar código, y la creación de objetos desde `main.py` deja en evidencia cómo se relacionan las clases. En resumen, la modularización y la separación de responsabilidades son prácticas fundamentales de la POO y del desarrollo profesional, porque favorecen la reutilización, el trabajo en equipo y la escalabilidad del software.

> (Note: Contains AI-generated content from Doubao.)