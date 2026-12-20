# Semana 4: Organización modular de un proyecto Python aplicando POO

- **Estudiante:** Valeria Lucio
- **Asignatura:** Programación Orientada a Objetos

## Descripción del sistema desarrollado

Se desarrolló un sistema básico de gestión de restaurante llamado `restaurante_app` aplicando Programación Orientada a Objetos (POO) y organización modular en Python. El sistema modela productos del menú, clientes y la administración general del restaurante, empleando constructores `__init__()`, atributos, métodos de gestión, el método especial `__str__()` e importaciones entre módulos.

## Estructura del proyecto

```text
parcial 1 semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada módulo
- `modelos/producto.py`: define la clase `Producto` con los atributos `nombre`, `categoria`, `precio` y `disponible`, además de los métodos `cambiar_disponibilidad()`, `aplicar_descuento()` y `__str__()`.
- `modelos/cliente.py`: define la clase `Cliente` con los atributos `nombre`, `cedula`, `mesa` y `pedido`, y los métodos `agregar_producto()`, `calcular_total()`, `mostrar_pedido()` y `__str__()`.
- `servicios/restaurante.py`: define la clase `Restaurante`, encargada de administrar la lista de productos (`menu`) y clientes (`clientes`), registrar nuevos elementos, asignar productos disponibles a los pedidos y mostrar reportes organizados en consola.
- `main.py`: punto de entrada del programa; importa las clases de `modelos` y `servicios`, instancia los objetos, ejecuta las operaciones principales y muestra la información en consola.

## Cómo ejecutar el programa

Desde la carpeta `parcial 1 semana 4/restaurante_app`:

```bash
python main.py
```

*(En Windows también puedes usar `py main.py` según tu instalación de Python).*

## Reflexión sobre la importancia de modularizar y separar responsabilidades

Organizar un proyecto en módulos y separar responsabilidades entre `modelos`, `servicios` y `main.py` hace que el código sea mucho más claro, ordenado y fácil de mantener. Cada archivo cumple un rol específico: los modelos representan las entidades del problema y sus datos, los servicios concentran la lógica de negocio que coordina esas entidades, y `main.py` únicamente inicia y demuestra el sistema. Gracias a esta separación, si en el futuro se necesita modificar cómo se calcula un pedido o agregar nuevas reglas al restaurante, los cambios se realizan en un módulo concreto sin afectar el resto del programa y permitiendo reutilizar las clases con facilidad.
