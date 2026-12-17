# Semana 2: Taller Práctico — Mi primer modelo orientado a objetos en Python

## Contexto y objetivo
Esta carpeta contiene la solución de la tarea de la **Semana 2** de la asignatura **Programación Orientada a Objetos**. El propósito es aplicar los fundamentos de la Programación Orientada a Objetos (POO) en Python mediante el modelado de un objeto del mundo real, implementando una clase con atributos, métodos y la creación de múltiples objetos independientes.

## Archivo del proyecto
- `automovil.py`: programa en Python que define la clase `Automovil` y ejecuta un flujo de demostración en la función `main()`.

## Descripción del modelo (`Automovil`)
Se eligió modelar un **automóvil** porque permite representar con claridad tanto sus características como su comportamiento y cambios de estado.

### Atributos de la clase
En el constructor `__init__` se definen los siguientes atributos de instancia:
- `marca` (`str`): fabricante del automóvil (por ejemplo, `"Toyota"`).
- `modelo` (`str`): modelo del vehículo (por ejemplo, `"Corolla"`).
- `anio` (`int`): año de fabricación.
- `color` (`str`): color del automóvil.
- `kilometraje` (`float`): distancia total recorrida en kilómetros (valor inicial por defecto: `0.0`).
- `encendido` (`bool`): estado del motor; inicia en `False` (apagado).

### Métodos de la clase
- `encender()`: cambia `encendido` a `True` si el automóvil estaba apagado; si ya lo estaba, lo informa por consola.
- `apagar()`: cambia `encendido` a `False` si el automóvil estaba encendido; si ya estaba apagado, lo informa por consola.
- `conducir(kilometros)`: verifica que `kilometros` sea mayor que `0` y que el automóvil esté encendido (`encendido == True`). Si se cumplen ambas condiciones, suma la distancia a `kilometraje` y muestra el nuevo total.
- `mostrar_informacion()`: imprime un resumen legible con la marca, modelo, año, color, kilometraje actual y estado (`Encendido` o `Apagado`).

## Objetos creados y uso
Dentro de la función `main()` se instancian dos objetos distintos de la clase `Automovil`:
1. `auto_1`: Toyota Corolla (`2022`), color Blanco, con `15000.0` km iniciales.
2. `auto_2`: Mazda 3 (`2024`), color Rojo, con `0.0` km iniciales.

El programa muestra el estado inicial de ambos vehículos, prueba la validación al intentar conducir `auto_1` mientras está apagado, enciende ambos automóviles, registra recorridos independientes con `conducir()`, apaga `auto_1` y finalmente imprime el estado final de cada objeto.

## Cómo ejecutar el programa
Desde una terminal ubicada dentro de la carpeta `parcial 1 semana 2`, ejecuta:

```bash
python automovil.py
```

*(En Windows también puedes usar `py automovil.py` según tu instalación de Python).*

### Salida esperada
```text
=== Estado inicial de los vehículos ===
Automóvil: Toyota Corolla (2022) | Color: Blanco | Kilometraje: 15000.0 km | Estado: Apagado
Automóvil: Mazda 3 (2024) | Color: Rojo | Kilometraje: 0.0 km | Estado: Apagado

=== Operaciones con el primer automóvil ===
No se puede conducir el Toyota Corolla porque está apagado.
El Toyota Corolla se ha encendido.
Conduciendo Toyota Corolla por 45.5 km. Kilometraje actual: 15045.5 km.
El Toyota Corolla se ha apagado.

=== Operaciones con el segundo automóvil ===
El Mazda 3 se ha encendido.
Conduciendo Mazda 3 por 120.0 km. Kilometraje actual: 120.0 km.

=== Estado final de los vehículos ===
Automóvil: Toyota Corolla (2022) | Color: Blanco | Kilometraje: 15045.5 km | Estado: Apagado
Automóvil: Mazda 3 (2024) | Color: Rojo | Kilometraje: 120.0 km | Estado: Encendido
```
