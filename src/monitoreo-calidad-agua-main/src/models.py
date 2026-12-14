from abc import ABC, abstractmethod
import random
from src.exceptions import SensorMalfunctionException, WaterQualityAlertException


class Sensor(ABC):
    MINIMO = 0.0
    MAXIMO = 100.0

    def __init__(self, id_sensor: str, ubicacion: str):
        self._id_sensor = id_sensor
        self._ubicacion = ubicacion
        self._activo = True
        self._minimo = self.MINIMO
        self._maximo = self.MAXIMO

    @property
    def id_sensor(self) -> str:
        return self._id_sensor

    @property
    def ubicacion(self) -> str:
        return self._ubicacion

    @property
    def limites(self) -> tuple:
        return (self._minimo, self._maximo)

    def configurar_limites(self, minimo: float, maximo: float) -> None:
        if not 0 <= minimo < maximo:
            raise ValueError("El mínimo debe ser 0 o más y menor que el máximo.")
        self._minimo = minimo
        self._maximo = maximo

    def _medir(self, desde: float, hasta: float) -> float:
        if not self._activo:
            raise SensorMalfunctionException(f"El sensor {self._id_sensor} está fuera de servicio.", 503)
        return round(random.uniform(desde, hasta), 2)

    def _revisar(self, valor: float, nombre: str) -> float:
        if not self._minimo <= valor <= self._maximo:
            raise WaterQualityAlertException(f"Alerta de {nombre}: {valor} en {self._ubicacion}")
        return valor

    @abstractmethod
    def leer_valor(self) -> float:
        pass


class SensorPH(Sensor):
    MINIMO = 6.5
    MAXIMO = 8.5

    def leer_valor(self) -> float:
        return self._revisar(self._medir(5.5, 9.0), "pH fuera de rango")


class SensorTurbidez(Sensor):
    MINIMO = 0.0
    MAXIMO = 5.0

    def leer_valor(self) -> float:
        return self._revisar(self._medir(0.5, 8.0), "turbidez (NTU)")


class SensorOxigeno(Sensor):
    MINIMO = 5.0
    MAXIMO = 14.0

    def leer_valor(self) -> float:
        return self._revisar(self._medir(3.0, 9.0), "oxígeno disuelto (mg/L)")
