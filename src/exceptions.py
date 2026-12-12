class SensorMalfunctionException(Exception):
    def __init__(self, mensaje: str, codigo_error: int = 500):
        super().__init__(mensaje)
        self.codigo_error = codigo_error


class WaterQualityAlertException(Exception):
    def __init__(self, mensaje: str, nivel_alerta: str = "CRÍTICO"):
        super().__init__(mensaje)
        self.nivel_alerta = nivel_alerta
