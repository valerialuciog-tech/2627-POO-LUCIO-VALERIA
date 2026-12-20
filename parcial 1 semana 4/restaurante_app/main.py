"""Archivo principal de ejecución del sistema de gestión de restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    """Punto de arranque: crea objetos, los registra y muestra los resultados."""
    # 1. Crear el servicio principal del restaurante
    restaurante = Restaurante(
        nombre="Sabores del Mar",
        direccion="Av. Malecón 245",
    )

    # 2. Crear objetos de la clase Producto (modelos)
    ceviche = Producto("Ceviche Mixto", "Plato fuerte", 9.50)
    arroz_marinero = Producto("Arroz Marinero", "Plato fuerte", 11.00)
    limonada = Producto("Limonada Imperial", "Bebida", 2.50)
    flan = Producto("Flan de Coco", "Postre", 3.50, disponible=False)

    # Aplicar un descuento y agregar los productos al menú del restaurante
    arroz_marinero.aplicar_descuento(10)
    for producto in (ceviche, arroz_marinero, limonada, flan):
        restaurante.agregar_producto(producto)

    # 3. Crear objetos de la clase Cliente (modelos) y registrarlos
    cliente_1 = Cliente("Andrea Mendoza", "1724891032", mesa=3)
    cliente_2 = Cliente("Carlos Vega", "0918273645", mesa=5)

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # 4. Gestionar pedidos a través del servicio Restaurante
    restaurante.asignar_producto_a_cliente(cliente_1, ceviche)
    restaurante.asignar_producto_a_cliente(cliente_1, limonada)
    restaurante.asignar_producto_a_cliente(cliente_1, flan)  # Producto agotado

    restaurante.asignar_producto_a_cliente(cliente_2, arroz_marinero)
    restaurante.asignar_producto_a_cliente(cliente_2, limonada)

    # 5. Mostrar información general, menú y pedidos registrados
    print("=== Resumen del Sistema ===")
    print(restaurante)
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
