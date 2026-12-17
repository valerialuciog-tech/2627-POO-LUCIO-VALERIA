"""Programa principal para demostrar el uso de la clase Mascota (POO)."""

from mascota import Mascota


def main() -> None:
    """Crea al menos dos objetos Mascota y ejecuta sus métodos."""
    # Creación de dos objetos independientes a partir de la clase Mascota
    mascota_1 = Mascota(nombre="Max", especie="Perro", edad=3)
    mascota_2 = Mascota(nombre="Luna", especie="Gato", edad=2)

    # Uso de los métodos definidos en cada objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    print()

    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()
