# modelos/cliente.py
# Modelo de dominio: representa a un cliente del restaurante.
# Almacena sus datos de contacto, la mesa asignada y el número de visitas.


class Cliente:
    """Representa a una persona que visita o consume en el restaurante."""

    def __init__(self, identificacion, nombre, telefono, mesa=None):
        # Constructor: inicializa los atributos del cliente.
        self.identificacion = identificacion  # Cédula o documento de identidad
        self.nombre = nombre                  # Nombre completo del cliente
        self.telefono = telefono              # Teléfono de contacto
        self.mesa = mesa                      # Número de mesa asignada (opcional)
        self.visitas = 0                      # Cantidad de visitas registradas

    def asignar_mesa(self, mesa):
        """Asigna o cambia la mesa donde se sienta el cliente."""
        self.mesa = mesa

    def registrar_visita(self):
        """Incrementa en 1 el contador de visitas del cliente."""
        self.visitas += 1

    def __str__(self):
        # Método especial: representa el cliente como texto al imprimirlo.
        mesa = f"Mesa {self.mesa}" if self.mesa is not None else "Sin mesa asignada"
        return (f"{self.identificacion} | {self.nombre} - Tel: {self.telefono} | "
                f"{mesa} | Visitas: {self.visitas}")
