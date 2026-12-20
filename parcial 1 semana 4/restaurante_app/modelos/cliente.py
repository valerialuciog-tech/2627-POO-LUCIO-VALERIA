"""Módulo cliente: define la entidad Cliente del restaurante."""

from modelos.producto import Producto


class Cliente:
    """Representa a un cliente que ocupa una mesa y realiza un pedido."""

    def __init__(self, nombre: str, cedula: str, mesa: int) -> None:
        """Inicializa un cliente con su nombre, cédula, mesa y pedido vacío."""
        self.nombre = nombre
        self.cedula = cedula
        self.mesa = mesa
        self.pedido: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        """Agrega un producto disponible a la lista del pedido del cliente."""
        if not producto.disponible:
            print(
                f"No se pudo agregar '{producto.nombre}' al pedido de "
                f"{self.nombre}: producto agotado."
            )
            return
        self.pedido.append(producto)

    def calcular_total(self) -> float:
        """Calcula el valor total a pagar sumando los precios del pedido."""
        return sum(producto.precio for producto in self.pedido)

    def mostrar_pedido(self) -> None:
        """Muestra en consola los productos solicitados por el cliente y el total."""
        if not self.pedido:
            print(f"  {self.nombre} aún no tiene productos en su pedido.")
            return

        print(f"  Detalle del pedido de {self.nombre} (Mesa {self.mesa}):")
        for item in self.pedido:
            print(f"   - {item.nombre}: ${item.precio:.2f}")
        print(f"  Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self) -> str:
        """Devuelve una representación en texto legible del cliente."""
        return (
            f"Cliente: {self.nombre} (CI: {self.cedula}) | "
            f"Mesa {self.mesa} | Productos pedidos: {len(self.pedido)}"
        )
