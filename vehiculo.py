class Vehiculo:
    def __init__(
        self,
        marca: str,
        modelo: str,
        anyo: int,
        tipo_combustible: str,
    ) -> None:
        self.marca: str = marca
        self.modelo: str = modelo
        self.anyo: int = anyo
        self.combustible: int = 100
        self.tipo_combustible: str = tipo_combustible
        self._encendido: bool = False

    def mostrar_informacion(self) -> str:
        return (
            f"Marca: {self.marca}\n"
            f"Modelo: {self.modelo}\n"
            f"Año: {self.anyo}\n"
            f"Combustible: {self.combustible}%\n"
            f"Tipo de combustible: {self.tipo_combustible}\n"
            f"Encendido: {'Sí' if self._encendido else 'No'}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()

    def arrancar(self) -> str:
        if self._encendido:
            return f"El vehículo {self.marca} {self.modelo} ya está arrancado."

        if self.combustible <= 0:
            return "No se puede arrancar el vehículo porque no tiene combustible."

        self._encendido = True

        return f"El vehículo {self.marca} {self.modelo} ha arrancado correctamente."


def main() -> None:
    vehiculo = Vehiculo("Toyota", "Corolla", 2020, "gasolina")
    print("Detalles del vehículo:")
    print(vehiculo)


if __name__ == "__main__":
    main()