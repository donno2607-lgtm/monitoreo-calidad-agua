from abc import ABC, abstractmethod
import random
from src.exceptions import SensorMalfunctionException, WaterQualityAlertException


class Sensor(ABC):
    def __init__(self, id_sensor: str, ubicacion: str):
        self._id_sensor = id_sensor
        self._ubicacion = ubicacion
        self._activo = True

    @property
    def id_sensor(self) -> str:
        return self._id_sensor

    @property
    def ubicacion(self) -> str:
        return self._ubicacion

    @abstractmethod
    def leer_valor(self) -> float:
        pass


class SensorPH(Sensor):
    def leer_valor(self) -> float:
        if not self._activo:
            raise SensorMalfunctionException(f"El sensor {self._id_sensor} está fuera de servicio.", 503)
        valor = round(random.uniform(5.5, 9.0), 2)
        if valor < 6.5 or valor > 8.5:
            raise WaterQualityAlertException(f"Alerta de pH fuera de rango seguro: {valor} en {self._ubicacion}")
        return valor


class SensorTurbidez(Sensor):
    def leer_valor(self) -> float:
        if not self._activo:
            raise SensorMalfunctionException(f"El sensor {self._id_sensor} no responde.", 503)
        valor = round(random.uniform(0.5, 8.0), 2)
        if valor > 5.0:
            raise WaterQualityAlertException(f"Alerta de alta turbidez: {valor} NTU en {self._ubicacion}")
        return valor
