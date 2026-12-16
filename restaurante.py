# servicios/restaurante.py
# Capa de servicios: clase que gestiona las operaciones principales del sistema.
# Aquí se administran las listas de productos y clientes, las altas,
# las consultas y los reportes en consola.

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Servicio principal que administra los productos y clientes registrados."""

    def __init__(self, nombre, direccion=""):
        # Constructor: datos del restaurante y colecciones vacías.
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []   # Lista de objetos de tipo Producto
        self.clientes = []    # Lista de objetos de tipo Cliente

    def agregar_producto(self, producto):
        """Registra un producto en el menú del restaurante."""
        if isinstance(producto, Producto):
            self.productos.append(producto)

    def agregar_cliente(self, cliente):
        """Registra un cliente en el sistema."""
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)

    def buscar_producto(self, codigo):
        """Busca un producto por su código y lo devuelve; None si no existe."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def mostrar_productos(self):
        """Imprime en consola el menú completo de productos."""
        print(f"\nMenú actual de {self.nombre} ({len(self.productos)} productos):")
        for producto in self.productos:
            print("  -", producto)

    def mostrar_clientes(self):
        """Imprime en consola el listado de clientes registrados."""
        print(f"\nClientes registrados ({len(self.clientes)}):")
        for cliente in self.clientes:
            print("  -", cliente)

    def __str__(self):
        # Método especial: resumen general del restaurante.
        return (f"Restaurante: {self.nombre}\n"
                f"Dirección: {self.direccion}\n"
                f"Productos registrados: {len(self.productos)} | "
                f"Clientes registrados: {len(self.clientes)}")
