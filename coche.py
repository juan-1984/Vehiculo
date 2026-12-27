from vehiculo import Vehiculo


class Coche(Vehiculo):
    def __init__(
        self,
        marca: str,
        modelo: str,
        anyo: int,
        tipo_combustible: str,
        numero_ruedas: int = 4,
        numero_puertas: int = 4,
    ) -> None:
        super().__init__(marca, modelo, anyo, tipo_combustible)
        self.numero_ruedas: int = numero_ruedas
        self.numero_puertas: int = numero_puertas

    def mostrar_informacion(self) -> str:
        return (
            f"{super().mostrar_informacion()}\n"
            f"Número de ruedas: {self.numero_ruedas}\n"
            f"Número de puertas: {self.numero_puertas}"
        )


def main() -> None:
    coche = Coche("Toyota", "Corolla", 2020, "gasolina")
    print("Detalles del coche:")
    print(coche)


if __name__ == "__main__":
    main()