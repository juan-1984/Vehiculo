from vehiculo import Vehiculo


class Motocicleta(Vehiculo):
    _numero_ruedas: int
    _cilindrada_cc: int
    _tiene_caballete_lateral: bool

    def __init__(
        self,
        marca: str,
        modelo: str,
        anyo: int,
        tipo_combustible: str,
        numero_ruedas: int = 2,
        cilindrada_cc: int = 125,
        tiene_caballete_lateral: bool = True,
    ) -> None:
        super().__init__(marca, modelo, anyo, tipo_combustible)
        self.numero_ruedas = numero_ruedas
        self.cilindrada_cc = cilindrada_cc
        self.tiene_caballete_lateral = tiene_caballete_lateral

    @property
    def numero_ruedas(self) -> int:
        return self._numero_ruedas

    @numero_ruedas.setter
    def numero_ruedas(self, valor: int) -> None:
        if type(valor) is not int:
            raise TypeError("El número de ruedas debe ser un número entero.")
        if valor <= 0:
            raise ValueError("El número de ruedas debe ser mayor que cero.")
        self._numero_ruedas = valor

    @property
    def cilindrada_cc(self) -> int:
        return self._cilindrada_cc

    @cilindrada_cc.setter
    def cilindrada_cc(self, valor: int) -> None:
        if type(valor) is not int:
            raise TypeError("La cilindrada debe ser un número entero.")
        if valor <= 0:
            raise ValueError("La cilindrada debe ser mayor que cero.")
        self._cilindrada_cc = valor

    @property
    def tiene_caballete_lateral(self) -> bool:
        return self._tiene_caballete_lateral

    @tiene_caballete_lateral.setter
    def tiene_caballete_lateral(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("El caballete lateral debe ser True o False.")
        self._tiene_caballete_lateral = valor

    def mostrar_informacion(self) -> str:
        if self.tiene_caballete_lateral:
            estado_caballete = "Sí"
        else:
            estado_caballete = "No"

        return (
            f"{super().mostrar_informacion()}\n"
            f"Número de ruedas: {self.numero_ruedas}\n"
            f"Cilindrada: {self.cilindrada_cc} cc\n"
            f"Caballete lateral: {estado_caballete}"
        )

def main() -> None:
    motocicleta = Motocicleta(
        marca="Honda",
        modelo="CB125F",
        anyo=2024,
        tipo_combustible="gasolina",
    )
    print("Detalles de la motocicleta:")
    print(motocicleta)
    motocicleta.cilindrada_cc = 250
    print("\nDespués de modificar la cilindrada:")
    print(motocicleta)
    motocicleta.tiene_caballete_lateral = False
    print("\nDespués de modificar el caballete lateral:")
    print(motocicleta)
    print("\nArrancando motocicleta:")
    print(motocicleta.arrancar())


if __name__ == "__main__":
    main()