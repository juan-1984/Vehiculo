from vehiculo import Vehiculo


class Camion(Vehiculo):
    def __init__(
        self,
        marca: str,
        modelo: str,
        anyo: int,
        tipo_combustible: str,
        numero_ruedas: int = 6,
        capacidad_carga_toneladas: float = 10.0,
        remolque: bool = False,
    ) -> None:
        super().__init__(marca, modelo, anyo, tipo_combustible)
        self.numero_ruedas: int = numero_ruedas
        self.capacidad_carga_toneladas: float = capacidad_carga_toneladas
        self.remolque: bool = remolque

    def mostrar_informacion(self) -> str:
        estado_remolque = "Sí" if self.remolque else "No"
        return (
            f"{super().mostrar_informacion()}\n"
            f"Número de ruedas: {self.numero_ruedas}\n"
            f"Capacidad de carga (toneladas): {self.capacidad_carga_toneladas}\n"
            f"Remolque: {estado_remolque}"
        )


def main() -> None:
    camion = Camion("Volvo", "FH", 2024, "diésel", remolque=True)
    print("Detalles del camión:")
    print(camion)


if __name__ == "__main__":
    main()