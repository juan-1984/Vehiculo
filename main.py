from typing import Optional

from camion import Camion
from coche import Coche
from motocicleta import Motocicleta
from vehiculo import Vehiculo


def crear_flota_inicial() -> list[Vehiculo]:
    return [
        Coche("Toyota", "Corolla", 2020, "gasolina"),
        Motocicleta("Honda", "CB125F", 2024, "gasolina"),
        Camion("Volvo", "FH", 2024, "diésel", remolque=True),
    ]


def mostrar_flota(flota: list[Vehiculo]) -> None:
    print("\nVehículos de la flota:")
    for indice, vehiculo in enumerate(flota, start=1):
        print(
            f"{indice}. {type(vehiculo).__name__}: "
            f"{vehiculo.marca} {vehiculo.modelo}"
        )


def seleccionar_vehiculo(flota: list[Vehiculo]) -> Optional[Vehiculo]:
    mostrar_flota(flota)

    try:
        indice = int(input("Selecciona el número del vehículo: ")) - 1
    except ValueError:
        print("Introduce un número válido.")
        return None

    if indice < 0 or indice >= len(flota):
        print("No existe un vehículo con ese número.")
        return None

    return flota[indice]


def main() -> None:
    flota = crear_flota_inicial()

    try:
        while True:
            print(
                "\nGestor de flota\n"
                "1. Mostrar flota\n"
                "2. Ver detalles de un vehículo\n"
                "3. Arrancar un vehículo\n"
                "4. Salir"
            )
            opcion = input("Elige una opción: ").strip()

            if opcion == "1":
                mostrar_flota(flota)
            elif opcion == "2":
                vehiculo = seleccionar_vehiculo(flota)
                if vehiculo is not None:
                    print(f"\n{vehiculo}")
            elif opcion == "3":
                vehiculo = seleccionar_vehiculo(flota)
                if vehiculo is not None:
                    print(vehiculo.arrancar())
            elif opcion == "4":
                print("Saliendo del gestor de flota.")
                break
            else:
                print("Opción no válida. Elige una opción del 1 al 4.")
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada interrumpida. Saliendo del gestor de flota.")


if __name__ == "__main__":
    main()
