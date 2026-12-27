import unittest

from camion import Camion
from vehiculo import Vehiculo


class TestCamion(unittest.TestCase):
    def setUp(self) -> None:
        self.camion = Camion("Volvo", "FH", 2024, "diésel")

    def test_camion_hereda_de_vehiculo(self) -> None:
        self.assertIsInstance(self.camion, Vehiculo)
        self.assertEqual(self.camion.marca, "Volvo")

    def test_remolque_no_se_asume_por_defecto(self) -> None:
        self.assertFalse(self.camion.remolque)
        self.assertIn("Remolque: No", str(self.camion))

    def test_se_puede_indicar_que_lleva_remolque(self) -> None:
        camion_con_remolque = Camion(
            "Volvo",
            "FH",
            2024,
            "diésel",
            remolque=True,
        )

        self.assertTrue(camion_con_remolque.remolque)
        self.assertIn("Remolque: Sí", str(camion_con_remolque))

    def test_mostrar_informacion_incluye_capacidad(self) -> None:
        informacion = self.camion.mostrar_informacion()

        self.assertIn("Número de ruedas: 6", informacion)
        self.assertIn("Capacidad de carga (toneladas): 10.0", informacion)


if __name__ == "__main__":
    unittest.main()
