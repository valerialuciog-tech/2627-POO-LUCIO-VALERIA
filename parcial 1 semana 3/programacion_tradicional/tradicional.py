"""Semana 3: Gestión de mascotas con Programación Tradicional.

Este programa resuelve el registro y la visualización de datos básicos de una
mascota utilizando únicamente variables, entrada por teclado y funciones,
sin emplear clases ni objetos.
"""


def solicitar_edad() -> int:
    """Solicita la edad de la mascota por teclado y valida que sea un entero no negativo."""
    while True:
        entrada = input("Ingresa la edad de la mascota (en años): ").strip()
        try:
            edad = int(entrada)
            if edad < 0:
                print("La edad no puede ser negativa. Intenta nuevamente.")
                continue
            return edad
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número entero.")


def registrar_mascota() -> tuple[str, str, int]:
    """Solicita por teclado los datos básicos de la mascota y los devuelve."""
    print("=== Registro de Mascota (Programación Tradicional) ===")

    nombre = input("Ingresa el nombre de la mascota: ").strip()
    while not nombre:
        print("El nombre no puede estar vacío.")
        nombre = input("Ingresa el nombre de la mascota: ").strip()

    especie = input("Ingresa la especie (ej. Perro, Gato, Ave): ").strip()
    while not especie:
        print("La especie no puede estar vacía.")
        especie = input("Ingresa la especie (ej. Perro, Gato, Ave): ").strip()

    edad = solicitar_edad()
    return nombre, especie, edad


def mostrar_informacion(nombre: str, especie: str, edad: int) -> None:
    """Muestra en consola los datos de la mascota de forma organizada."""
    print("\n=== Información de la Mascota Registrada ===")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")


def main() -> None:
    """Función principal que coordina el registro y la impresión de datos."""
    # Se obtienen los datos en variables independientes mediante una función
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()

    # Se pasan las variables a la función encargada de mostrar la información
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


if __name__ == "__main__":
    main()
