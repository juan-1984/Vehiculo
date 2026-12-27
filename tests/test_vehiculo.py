import unittest

from vehiculo import Vehiculo


class TestVehiculo(unittest.TestCase):
    def setUp(self) -> None:
        self.vehiculo = Vehiculo("Toyota", "Corolla", 2020, "gasolina")

    def test_mostrar_informacion(self) -> None:
        informacion = self.vehiculo.mostrar_informacion()

        self.assertIn("Toyota", informacion)
        self.assertIn("Corolla", informacion)
        self.assertIn("2020", informacion)
        self.assertIn("100%", informacion)
        self.assertIn("gasolina", informacion)
        self.assertIn("Encendido: No", informacion)

    def test_convertir_a_texto_muestra_informacion(self) -> None:
        self.assertEqual(str(self.vehiculo), self.vehiculo.mostrar_informacion())

    def test_arrancar_con_combustible(self) -> None:
        mensaje = self.vehiculo.arrancar()

        self.assertIn("correctamente", mensaje)
        self.assertTrue(self.vehiculo._encendido)

    def test_arrancar_si_ya_esta_encendido(self) -> None:
        self.vehiculo.arrancar()

        mensaje = self.vehiculo.arrancar()

        self.assertIn("ya está arrancado", mensaje)

    def test_no_arrancar_sin_combustible(self) -> None:
        self.vehiculo.combustible = 0

        mensaje = self.vehiculo.arrancar()

        self.assertIn("no tiene combustible", mensaje)
        self.assertFalse(self.vehiculo._encendido)


if __name__ == "__main__":
    unittest.main()
