import unittest

from coche import Coche
from vehiculo import Vehiculo


class TestCoche(unittest.TestCase):
    def setUp(self) -> None:
        self.coche = Coche("Toyota", "Corolla", 2020, "gasolina")

    def test_coche_hereda_de_vehiculo(self) -> None:
        self.assertIsInstance(self.coche, Vehiculo)
        self.assertEqual(self.coche.marca, "Toyota")
        self.assertEqual(self.coche.modelo, "Corolla")

    def test_valores_predeterminados(self) -> None:
        self.assertEqual(self.coche.numero_ruedas, 4)
        self.assertEqual(self.coche.numero_puertas, 4)

    def test_se_pueden_indicar_ruedas_y_puertas(self) -> None:
        coche_personalizado = Coche(
            "Ford",
            "Focus",
            2022,
            "gasolina",
            numero_ruedas=4,
            numero_puertas=5,
        )

        self.assertEqual(coche_personalizado.numero_ruedas, 4)
        self.assertEqual(coche_personalizado.numero_puertas, 5)

    def test_mostrar_informacion_incluye_atributos_de_coche(self) -> None:
        informacion = self.coche.mostrar_informacion()

        self.assertIn("Toyota", informacion)
        self.assertIn("Número de ruedas: 4", informacion)
        self.assertIn("Número de puertas: 4", informacion)

    def test_convertir_coche_a_texto_muestra_sus_atributos(self) -> None:
        informacion = str(self.coche)

        self.assertIn("Combustible: 100%", informacion)
        self.assertIn("Número de ruedas: 4", informacion)
        self.assertIn("Número de puertas: 4", informacion)


if __name__ == "__main__":
    unittest.main()
