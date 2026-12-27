# SDD: Sistema de vehículos

## 1. Propósito y alcance

El proyecto es una aplicación de consola para practicar programación orientada a objetos. Define un vehículo base y tres especializaciones —coche, motocicleta y camión— y un gestor de flota que permite listarlos, consultar detalles y arrancarlos.

No incluye persistencia de datos, consumo de combustible, interfaz gráfica ni servicios externos. La flota inicial se crea en memoria cada vez que se ejecuta el programa.

## 2. Estructura del proyecto

```text
Vehiculo/
├── vehiculo.py
├── coche.py
├── motocicleta.py
├── camion.py
├── main.py
├── SDD.md
└── tests/
    ├── __init__.py
    ├── test_vehiculo.py
    ├── test_coche.py
    ├── test_motocicleta.py
    ├── test_camion.py
    └── test_main.py
```

`main.py` es el punto de entrada recomendado para usar la aplicación completa. Los módulos de cada clase también tienen un `main()` pequeño para mostrar un ejemplo aislado.

## 3. Arquitectura y objetos

```text
Vehiculo
├── Coche
├── Motocicleta
└── Camion
```

Las clases derivadas llaman a `super().__init__()` para inicializar los atributos comunes. También sobrescriben `mostrar_informacion()` y llaman a la implementación padre con `super()`. `Vehiculo.__str__()` delega en `mostrar_informacion()`, por lo que `print(objeto)` muestra los atributos comunes y los de la subclase.

### `Vehiculo` — `vehiculo.py`

Clase base con estos atributos:

| Atributo | Tipo | Valor inicial | Descripción |
|---|---|---:|---|
| `marca` | `str` | Constructor | Fabricante |
| `modelo` | `str` | Constructor | Modelo |
| `anyo` | `int` | Constructor | Año de fabricación |
| `tipo_combustible` | `str` | Constructor | Combustible utilizado |
| `combustible` | `int` | `100` | Nivel de combustible, en porcentaje |
| `_encendido` | `bool` | `False` | Estado interno de encendido |

`mostrar_informacion() -> str` construye la representación de los atributos. `arrancar() -> str` devuelve un mensaje; no arranca de nuevo un vehículo ya encendido y no lo enciende si `combustible <= 0`. En caso contrario, cambia `_encendido` a `True`.

### `Coche` — `coche.py`

Subclase de `Vehiculo`. Añade `numero_ruedas` (predeterminado en 4) y `numero_puertas` (predeterminado en 4). Amplía la información heredada con esos valores.

### `Motocicleta` — `motocicleta.py`

Subclase de `Vehiculo`. Añade `numero_ruedas` (2), `cilindrada_cc` (125) y `tiene_caballete_lateral` (`True`) por defecto. Los tres atributos se exponen mediante propiedades. Ruedas y cilindrada deben ser enteros mayores que cero; un tipo no entero produce `TypeError` y un valor no positivo produce `ValueError`. El caballete debe ser `bool`; otro tipo produce `TypeError`.

### `Camion` — `camion.py`

Subclase de `Vehiculo`. Añade `numero_ruedas` (6), `capacidad_carga_toneladas` (10.0) y `remolque` (`False`) por defecto. La información muestra el estado del remolque como “Sí” o “No”.

## 4. Gestor de flota — `main.py`

`crear_flota_inicial() -> list[Vehiculo]` crea un `Coche`, una `Motocicleta` y un `Camion`. El menú principal repite estas opciones:

1. **Mostrar flota:** número, tipo, marca y modelo.
2. **Ver detalles:** pide un segundo dato, el número del vehículo (1, 2 o 3), e imprime todos sus atributos.
3. **Arrancar:** también pide el número del vehículo y muestra el mensaje de `arrancar()`.
4. **Salir.**

`mostrar_flota()` presenta el resumen. `seleccionar_vehiculo()` valida que la selección sea numérica y esté dentro del rango; ante un valor incorrecto informa al usuario y devuelve `None`. `main()` comprueba ese resultado antes de usar el vehículo. Las opciones no reconocidas se notifican sin cerrar el programa; EOF o Ctrl+C cierran el gestor con un mensaje.

El uso de la anotación `list[Vehiculo]` permite guardar instancias de las tres subclases en una sola flota. Las llamadas a `mostrar_informacion()` y `arrancar()` aprovechan el comportamiento heredado y sobrescrito, sin tener que separar los tipos en el menú.

## 5. Pruebas

La suite usa `unittest`, parte de la biblioteca estándar:

- `tests/test_vehiculo.py`: representación, arranque normal, arranque repetido y combustible vacío.
- `tests/test_coche.py`: herencia, valores predeterminados/personalizados e información.
- `tests/test_motocicleta.py`: herencia, atributos, validación de tipo/rango e información.
- `tests/test_camion.py`: herencia, valores predeterminados, remolque presente/ausente e información de carga.
- `tests/test_main.py`: composición de la flota, opciones de detalle/arranque, selección inválida y fin de entrada.

## 6. Dependencias y entorno

- Python; el proyecto se ha probado con Python 3.13.17.
- No hay dependencias externas ni se requiere instalar paquetes con `pip`.
- `unittest`, `typing`, `contextlib` e `io` pertenecen a la biblioteca estándar.
- Se recomienda usar el intérprete del entorno virtual configurado para el proyecto.

## 7. Ejecución y pruebas

Abre PowerShell en la carpeta raíz del proyecto. Si aún no existe el entorno virtual, créalo una vez:

```powershell
py -m venv .venv
```

Activa el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Al activarse, el prompt suele mostrar `(.venv)`. Para salir del entorno virtual:

```powershell
deactivate
```

Con el entorno activado, ejecuta el gestor de flota:

```powershell
python .\main.py
```

Para ejecutar un ejemplo independiente de cada clase:

```powershell
python .\vehiculo.py
python .\coche.py
python .\motocicleta.py
python .\camion.py
```

Para ejecutar todas las pruebas:

```powershell
python -m unittest discover -v
```

Para ejecutar las pruebas de un módulo concreto:

```powershell
python -m unittest -v tests.test_vehiculo
python -m unittest -v tests.test_coche
python -m unittest -v tests.test_motocicleta
python -m unittest -v tests.test_camion
python -m unittest -v tests.test_main
```

Estos comandos usan el `python` del entorno virtual mientras esté activado. Si el entorno seleccionado en VS Code tiene otro nombre, sustituye `.venv` por el nombre de esa carpeta en el comando de activación.

## 8. Guía para ampliar el proyecto

Para añadir otro tipo de vehículo:

1. Crea un módulo con una clase que herede de `Vehiculo`.
2. En su constructor, inicializa la parte común con `super().__init__(marca, modelo, anyo, tipo_combustible)` y define los atributos propios.
3. Sobrescribe `mostrar_informacion()` y añade el resultado de `super().mostrar_informacion()`. No hace falta redefinir `__str__()`.
4. Añade una instancia a `crear_flota_inicial()` si debe formar parte de la flota inicial.
5. Crea pruebas en `tests/` para herencia, valores propios y representación; actualiza este documento.

## 9. Validación y límites conocidos

Las anotaciones de tipo documentan el uso esperado, pero no validan por sí solas los valores en tiempo de ejecución. La validación explícita actualmente está en las propiedades de `Motocicleta`; `Coche` y `Camion` no validan rangos o tipos de sus atributos específicos. Las excepciones de validación de motocicleta son intencionales y deben ser capturadas por quien use esas propiedades si necesita recuperarse de un valor incorrecto.
