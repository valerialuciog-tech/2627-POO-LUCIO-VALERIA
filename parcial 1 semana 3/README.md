# Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

- **Estudiante:** Valeria Lucio
- **Asignatura:** Programación Orientada a Objetos

## Descripción de los programas desarrollados

En esta actividad se implementaron dos soluciones en Python para resolver el mismo problema: registrar y mostrar la información básica de una mascota (`nombre`, `especie` y `edad`), aplicando dos paradigmas distintos.

### Estructura de archivos
```text
parcial 1 semana 3/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)
- Resuelve el problema sin utilizar clases ni objetos.
- Separa la lógica en funciones (`solicitar_edad`, `registrar_mascota`, `mostrar_informacion` y `main`).
- Solicita el nombre, especie y edad de la mascota por teclado (`input()`), valida la entrada numérica de la edad, almacena los datos en variables independientes y los pasa como argumentos entre funciones para mostrarlos en consola.

### 2. Programación Orientada a Objetos (`programacion_poo/`)
- Divide el programa en dos módulos:
  - `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
  - `main.py`: importa la clase `Mascota`, crea dos objetos independientes (`mascota_1` y `mascota_2`) y ejecuta sus métodos para mostrar los datos y el sonido correspondiente a cada especie.

## Cómo ejecutar los programas

Desde la carpeta `parcial 1 semana 3`:

```bash
# Ejecutar solución tradicional (solicita datos por teclado)
python programacion_tradicional/tradicional.py

# Ejecutar solución orientada a objetos
python programacion_poo/main.py
```

*(En Windows también puedes usar `py` en lugar de `python` según tu configuración).*

## Reflexión: diferencias entre Programación Tradicional y Programación Orientada a Objetos

Al resolver el mismo problema con ambos enfoques se observan diferencias claras en la organización y mantenimiento del código:

1. **Organización de datos y lógica:** En la programación tradicional, los datos (variables `nombre`, `especie`, `edad`) están separados de las funciones que operan sobre ellos, por lo que hay que pasar esos valores manualmente como parámetros. En POO, la clase `Mascota` agrupa en una sola unidad tanto los datos (atributos) como las acciones (métodos).
2. **Abstracción y modelado del mundo real:** Con POO es más natural representar entidades reales como `Mascota`, ya que cada objeto (`mascota_1`, `mascota_2`) conserva su propio estado interno y responde a comportamientos propios (`mostrar_informacion()`, `hacer_sonido()`).
3. **Escalabilidad y reutilización:** Si el sistema crece para manejar decenas de mascotas o agregar nuevos comportamientos (por ejemplo, vacunar o actualizar edad), en el enfoque tradicional habría que administrar múltiples variables o listas en paralelo y modificar varias funciones. En POO basta con ampliar la clase `Mascota` e instanciar nuevos objetos sin duplicar lógica.
4. **Modularidad:** Separar la definición de la clase en `mascota.py` y su ejecución en `main.py` mantiene el código más limpio, fácil de leer y reutilizable en otros módulos.
