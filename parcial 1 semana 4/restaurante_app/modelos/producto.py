"""Módulo producto: define la entidad Producto del restaurante."""


class Producto:
    """Representa un plato o bebida disponible en el menú del restaurante."""

    def __init__(
        self,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool = True,
    ) -> None:
        """Inicializa un producto con nombre, categoría, precio y disponibilidad."""
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza el estado de disponibilidad del producto en el menú."""
        self.disponible = disponible

    def aplicar_descuento(self, porcentaje: float) -> None:
        """Aplica un descuento porcentual válido al precio del producto."""
        if 0 < porcentaje < 100:
            descuento = self.precio * (porcentaje / 100)
            self.precio -= descuento

    def __str__(self) -> str:
        """Devuelve una representación en texto legible del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"
