from src.models import SensorPH, SensorTurbidez
from src.exceptions import SensorMalfunctionException, WaterQualityAlertException


def ejecutar_simulacion():
    print("=== INICIANDO SISTEMA DE MONITOREO DE CALIDAD DEL AGUA (ODS 6) ===")
    red_sensores = [
        SensorPH("PH-001", "Río Lerma - Tramo A"),
        SensorTurbidez("TURB-001", "Río Lerma - Tramo A"),
        SensorPH("PH-002", "Lago Chapala - Zona Norte")
    ]
    for sensor in red_sensores:
        try:
            lectura = sensor.leer_valor()
            print(f"[OK] Sensor {sensor.id_sensor} ({sensor.ubicacion}): Lectura normal = {lectura}")
        except WaterQualityAlertException as e:
            print(f"[ALERTA DE CALIDAD] Sensor {sensor.id_sensor}: {e}")
        except SensorMalfunctionException as e:
            print(f"[ERROR DE HARDWARE] Sensor {sensor.id_sensor}: {e}")


if __name__ == "__main__":
    ejecutar_simulacion()
