import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from camion import Camion
from coche import Coche
from main import crear_flota_inicial, main
from motocicleta import Motocicleta


class TestGestorFlota(unittest.TestCase):
    def test_crea_una_flota_con_cada_tipo_de_vehiculo(self) -> None:
        flota = crear_flota_inicial()

        self.assertEqual(len(flota), 3)
        self.assertIsInstance(flota[0], Coche)
        self.assertIsInstance(flota[1], Motocicleta)
        self.assertIsInstance(flota[2], Camion)

    def test_puede_mostrar_detalles_y_salir(self) -> None:
        salida = io.StringIO()
        with patch("builtins.input", side_effect=["2", "1", "4"]):
            with redirect_stdout(salida):
                main()

        self.assertIn("Marca: Toyota", salida.getvalue())
        self.assertIn("Saliendo del gestor de flota.", salida.getvalue())

    def test_puede_arrancar_un_vehiculo_seleccionado(self) -> None:
        salida = io.StringIO()
        with patch("builtins.input", side_effect=["3", "1", "4"]):
            with redirect_stdout(salida):
                main()

        self.assertIn("ha arrancado correctamente", salida.getvalue())

    def test_opcion_no_numerica_se_maneja(self) -> None:
        salida = io.StringIO()
        with patch("builtins.input", side_effect=["2", "no es número", "4"]):
            with redirect_stdout(salida):
                main()

        self.assertIn("Introduce un número válido.", salida.getvalue())

    def test_indice_fuera_de_rango_se_maneja(self) -> None:
        salida = io.StringIO()
        with patch("builtins.input", side_effect=["2", "99", "4"]):
            with redirect_stdout(salida):
                main()

        self.assertIn("No existe un vehículo con ese número.", salida.getvalue())

    def test_fin_de_entrada_cierra_el_gestor_sin_error(self) -> None:
        salida = io.StringIO()
        with patch("builtins.input", side_effect=EOFError):
            with redirect_stdout(salida):
                main()

        self.assertIn("Entrada interrumpida.", salida.getvalue())


if __name__ == "__main__":
    unittest.main()
