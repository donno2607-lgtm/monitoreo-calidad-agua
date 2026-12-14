import unittest
from src.models import SensorPH, SensorOxigeno
from src.exceptions import WaterQualityAlertException


class TestFase3(unittest.TestCase):

    def test_limites_no_validos(self):
        sensor = SensorPH("PH-01", "Zona A")
        with self.assertRaises(ValueError):
            sensor.configurar_limites(9, 2)

    def test_alerta_oxigeno(self):
        sensor = SensorOxigeno("OX-01", "Zona A")
        sensor.configurar_limites(10, 14)
        with self.assertRaises(WaterQualityAlertException):
            sensor.leer_valor()


if __name__ == "__main__":
    unittest.main()