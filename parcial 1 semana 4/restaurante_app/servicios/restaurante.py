"""Módulo restaurante: contiene la lógica de servicio para gestionar el restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el menú de productos y los clientes registrados del restaurante."""

    def __init__(self, nombre: str, direccion: str) -> None:
        """Inicializa el restaurante con su nombre, dirección, menú y clientes."""
        self.nombre = nombre
        self.direccion = direccion
        self.menu: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        """Registra un nuevo producto en el menú del restaurante."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un nuevo cliente en el sistema del restaurante."""
        self.clientes.append(cliente)

    def asignar_producto_a_cliente(
        self, cliente: Cliente, producto: Producto
    ) -> None:
        """Verifica que el producto pertenezca al menú y lo agrega al pedido."""
        if producto not in self.menu:
            print(f"El producto '{producto.nombre}' no pertenece al menú.")
            return
        cliente.agregar_producto(producto)

    def mostrar_menu(self) -> None:
        """Imprime de forma organizada todos los productos registrados en el menú."""
        print(f"\n=== Menú de {self.nombre} ===")
        if not self.menu:
            print("No hay productos registrados en el menú.")
            return
        for indice, producto in enumerate(self.menu, start=1):
            print(f"{indice}. {producto}")

    def mostrar_clientes(self) -> None:
        """Imprime los clientes registrados y el detalle de sus pedidos."""
        print(f"\n=== Clientes atendidos en {self.nombre} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(cliente)
            cliente.mostrar_pedido()

    def __str__(self) -> str:
        """Devuelve un resumen general del estado actual del restaurante."""
        return (
            f"Restaurante '{self.nombre}' ({self.direccion}) | "
            f"Productos en menú: {len(self.menu)} | "
            f"Clientes registrados: {len(self.clientes)}"
        )
