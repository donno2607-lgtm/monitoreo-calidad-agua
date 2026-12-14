from datetime import datetime

from src.manager import GestorSensores
from src.models import SensorPH, SensorTurbidez, SensorOxigeno

ARCHIVO_LOG = "auditoria.log"


def mostrar(registro):
    detalle = registro["lectura"] if registro["estado"] == "OK" else registro["mensaje"]
    print(f"[{registro['estado']}] {registro['id']} ({registro['ubicacion']}): {detalle}")


def guardar_log(registros):
    with open(ARCHIVO_LOG, "a", encoding="utf-8") as archivo:
        for r in registros:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            archivo.write(f"{fecha} | {r['id']} | {r['estado']} | {r['lectura']} | {r['mensaje']}\n")


def main():
    sensores = {
        s.id_sensor: s
        for s in [
            SensorPH("PH-001", "Río Lerma - Tramo A"),
            SensorTurbidez("TURB-001", "Río Lerma - Tramo A"),
            SensorOxigeno("OX-001", "Lago Chapala - Zona Norte"),
        ]
    }
    gestor = GestorSensores()
    for sensor in sensores.values():
        gestor.agregar_sensor(sensor)

    ultimos = []
    while True:
        print("\n=== MONITOREO DE CALIDAD DEL AGUA (ODS 6) ===")
        print("1. Leer todos los sensores")
        print("2. Buscar sensor por ID")
        print("3. Configurar límites")
        print("0. Salir")
        opcion = input("Opción: ").strip()

        if opcion == "0":
            break
        elif opcion == "1":
            ultimos = gestor.recolectar_datos_masivos()
            for registro in ultimos:
                mostrar(registro)
            guardar_log(ultimos)
            print(f"Lecturas guardadas en {ARCHIVO_LOG}")
        elif opcion in ("2", "3"):
            print("IDs:", ", ".join(sensores))
            sensor = sensores.get(input("ID del sensor: ").strip().upper())
            if sensor is None:
                print("No existe un sensor con ese ID.")
            elif opcion == "2":
                print(f"Tipo: {type(sensor).__name__}")
                print(f"Ubicación: {sensor.ubicacion}")
                print(f"Límites: {sensor.limites}")
                for registro in ultimos:
                    if registro["id"] == sensor.id_sensor:
                        mostrar(registro)
            else:
                try:
                    minimo = float(input("Nuevo mínimo: "))
                    maximo = float(input("Nuevo máximo: "))
                    sensor.configurar_limites(minimo, maximo)
                    print("Límites actualizados.")
                except ValueError as e:
                    print(f"Dato no válido: {e}")
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()