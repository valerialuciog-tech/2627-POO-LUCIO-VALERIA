"""Taller Práctico - Semana 2: Mi primer modelo orientado a objetos en Python.

Este programa modela un automóvil del mundo real mediante una clase en Python,
demostrando la definición de atributos, métodos y la creación de múltiples objetos.
"""


class Automovil:
    """Representa un automóvil con sus características básicas y estado de uso."""

    def __init__(
        self,
        marca: str,
        modelo: str,
        anio: int,
        color: str,
        kilometraje: float = 0.0,
    ) -> None:
        """Inicializa un nuevo automóvil con sus atributos principales."""
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.kilometraje = kilometraje
        self.encendido = False

    def encender(self) -> None:
        """Enciende el motor del automóvil si se encuentra apagado."""
        if self.encendido:
            print(f"El {self.marca} {self.modelo} ya está encendido.")
            return
        self.encendido = True
        print(f"El {self.marca} {self.modelo} se ha encendido.")

    def apagar(self) -> None:
        """Apaga el motor del automóvil si se encuentra encendido."""
        if not self.encendido:
            print(f"El {self.marca} {self.modelo} ya está apagado.")
            return
        self.encendido = False
        print(f"El {self.marca} {self.modelo} se ha apagado.")

    def conducir(self, kilometros: float) -> None:
        """Recorre una distancia en kilómetros si el automóvil está encendido."""
        if kilometros <= 0:
            print("La distancia a recorrer debe ser mayor que cero.")
            return
        if not self.encendido:
            print(
                f"No se puede conducir el {self.marca} {self.modelo} "
                "porque está apagado."
            )
            return

        self.kilometraje += kilometros
        print(
            f"Conduciendo {self.marca} {self.modelo} por {kilometros:.1f} km. "
            f"Kilometraje actual: {self.kilometraje:.1f} km."
        )

    def mostrar_informacion(self) -> None:
        """Muestra en consola los atributos y el estado actual del automóvil."""
        estado = "Encendido" if self.encendido else "Apagado"
        print(
            f"Automóvil: {self.marca} {self.modelo} ({self.anio}) | "
            f"Color: {self.color} | "
            f"Kilometraje: {self.kilometraje:.1f} km | "
            f"Estado: {estado}"
        )


def main() -> None:
    """Crea dos objetos Automovil y prueba sus métodos."""
    auto_1 = Automovil(
        marca="Toyota",
        modelo="Corolla",
        anio=2022,
        color="Blanco",
        kilometraje=15000.0,
    )
    auto_2 = Automovil(
        marca="Mazda",
        modelo="3",
        anio=2024,
        color="Rojo",
    )

    print("=== Estado inicial de los vehículos ===")
    auto_1.mostrar_informacion()
    auto_2.mostrar_informacion()

    print("\n=== Operaciones con el primer automóvil ===")
    auto_1.conducir(20)  # Intento de conducir apagado para verificar validación
    auto_1.encender()
    auto_1.conducir(45.5)
    auto_1.apagar()

    print("\n=== Operaciones con el segundo automóvil ===")
    auto_2.encender()
    auto_2.conducir(120)

    print("\n=== Estado final de los vehículos ===")
    auto_1.mostrar_informacion()
    auto_2.mostrar_informacion()


if __name__ == "__main__":
    main()
