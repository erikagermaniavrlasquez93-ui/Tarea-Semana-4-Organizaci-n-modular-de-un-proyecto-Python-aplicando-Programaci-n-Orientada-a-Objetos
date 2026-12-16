# modelos/producto.py
# Modelo de dominio: representa un producto del menú (plato, bebida o postre).
# Aquí solo se declara la entidad y sus operaciones básicas; no se gestiona
# la lista de productos (esa responsabilidad pertenece al servicio).


class Producto:
    """Representa un producto disponible en el restaurante."""

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        # Constructor: inicializa los atributos del producto.
        self.codigo = codigo          # Identificador único del producto (ej. P001)
        self.nombre = nombre          # Nombre del plato, bebida o postre
        self.categoria = categoria    # Plato, Bebida o Postre
        self.precio = precio          # Precio en dólares (USD)
        self.disponible = disponible  # Estado: True = en venta, False = agotado

    def cambiar_disponibilidad(self, disponible):
        """Permite marcar un producto como disponible o agotado."""
        self.disponible = disponible

    def mostrar_info(self):
        """Devuelve una representación legible del producto con su estado."""
        estado = "Disponible" if self.disponible else "Agotado"
        return (f"{self.codigo} | {self.nombre} ({self.categoria}) - "
                f"${self.precio:.2f} | {estado}")

    def __str__(self):
        # Método especial: convierte el objeto en texto al imprimirlo.
        return self.mostrar_info()
