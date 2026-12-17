"""Módulo que define la clase Mascota bajo el paradigma orientado a objetos."""

# Mapeo uniforme de especies comunes a su sonido característico
SONIDOS_POR_ESPECIE = {
    "perro": "¡Guau, guau!",
    "gato": "¡Miau, miau!",
    "ave": "¡Pío, pío!",
    "pajaro": "¡Pío, pío!",
    "pájaro": "¡Pío, pío!",
    "vaca": "¡Muuu!",
    "pato": "¡Cuac, cuac!",
}


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos principales."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """Inicializa una instancia de Mascota con nombre, especie y edad."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los atributos de la mascota de forma ordenada."""
        print("=== Información de la Mascota (POO) ===")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")

    def hacer_sonido(self) -> None:
        """Imprime el sonido característico de la mascota según su especie."""
        clave_especie = self.especie.strip().lower()
        sonido = SONIDOS_POR_ESPECIE.get(
            clave_especie,
            f"hace un sonido característico de {self.especie}.",
        )
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
