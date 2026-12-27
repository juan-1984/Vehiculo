import unittest

from motocicleta import Motocicleta
from vehiculo import Vehiculo


class TestMotocicleta(unittest.TestCase):
    def setUp(self) -> None:
        self.motocicleta = Motocicleta("Honda", "CB125F", 2024, "gasolina")

    def test_hereda_de_vehiculo(self) -> None:
        self.assertIsInstance(self.motocicleta, Vehiculo)
        self.assertEqual(self.motocicleta.marca, "Honda")

    def test_atributos_especificos_por_defecto(self) -> None:
        self.assertEqual(self.motocicleta.numero_ruedas, 2)
        self.assertEqual(self.motocicleta.cilindrada_cc, 125)
        self.assertTrue(self.motocicleta.tiene_caballete_lateral)

    def test_puede_configurar_atributos_especificos(self) -> None:
        motocicleta = Motocicleta(
            "Yamaha",
            "MT-07",
            2024,
            "gasolina",
            cilindrada_cc=689,
            tiene_caballete_lateral=False,
        )

        self.assertEqual(motocicleta.cilindrada_cc, 689)
        self.assertFalse(motocicleta.tiene_caballete_lateral)

    def test_numero_ruedas_valida_tipo_y_rango(self) -> None:
        with self.assertRaises(TypeError):
            self.motocicleta.numero_ruedas = 2.5

        with self.assertRaises(ValueError):
            self.motocicleta.numero_ruedas = 0

    def test_cilindrada_valida_tipo_y_rango(self) -> None:
        with self.assertRaises(TypeError):
            self.motocicleta.cilindrada_cc = "125"

        with self.assertRaises(ValueError):
            self.motocicleta.cilindrada_cc = -1

    def test_caballete_lateral_solo_acepta_booleanos(self) -> None:
        with self.assertRaises(TypeError):
            self.motocicleta.tiene_caballete_lateral = "Sí"

    def test_mostrar_informacion_incluye_atributos_especificos(self) -> None:
        informacion = str(self.motocicleta)

        self.assertIn("Número de ruedas: 2", informacion)
        self.assertIn("Cilindrada: 125 cc", informacion)
        self.assertIn("Caballete lateral: Sí", informacion)


if __name__ == "__main__":
    unittest.main()
