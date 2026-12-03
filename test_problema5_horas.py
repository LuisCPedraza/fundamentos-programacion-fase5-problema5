import unittest
from contextlib import redirect_stdout
from io import StringIO

from problema5_horas import calcular_total_y_clasificar, main


class TestCalcularTotalYClasificar(unittest.TestCase):
    def test_40_horas_semanales_es_horario_estandar(self):
        recurso = ["Recurso de prueba", 8, 8, 8, 8, 8]

        resultado = calcular_total_y_clasificar(recurso)

        self.assertEqual(resultado, (40, "Horario estándar"))

    def test_mas_de_40_horas_es_sobretiempo(self):
        recurso = ["Recurso de prueba", 8, 8, 8, 8, 9]

        resultado = calcular_total_y_clasificar(recurso)

        self.assertEqual(resultado, (41, "Sobretiempo"))


class TestReporte(unittest.TestCase):
    def test_main_muestra_los_cuatro_recursos_y_sus_resultados(self):
        salida = StringIO()

        with redirect_stdout(salida):
            main()

        reporte = salida.getvalue()
        resultados_esperados = [
            ("Recurso 1", 40, "Horario estándar"),
            ("Recurso 2", 45, "Sobretiempo"),
            ("Recurso 3", 38, "Horario estándar"),
            ("Recurso 4", 42, "Sobretiempo"),
        ]

        for nombre, total, clasificacion in resultados_esperados:
            fila_esperada = f"{nombre:<18}{total:<18}{clasificacion}"
            self.assertIn(fila_esperada, reporte)


if __name__ == "__main__":
    unittest.main()
