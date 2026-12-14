# Sistema de Monitoreo de Calidad del Agua (IoT Simulator)

Proyecto Integrador POO, ODS 6: Agua limpia y saneamiento. UVM Campus San Rafael-Reforma.

**Equipo 2:** Donnovan Yahir Vargas Montoya (Scrum Master), Cobos Moreno Heber (Product Owner), Juan Manuel Millan Rosalino (Desarrollo).

## Requisitos
Python 3. No usa librerías externas.

## Ejecución
Desde la carpeta principal:

    python3 main.py

## Menú
1. Leer todos los sensores (guarda el resultado en `auditoria.log`).
2. Buscar un sensor por ID (PH-001, TURB-001, OX-001).
3. Configurar los límites de un sensor.
0. Salir.

## Pruebas

    python3 -m unittest src.tests.test_models src.tests.test_fase3 -v

## Limitaciones
Las lecturas son simuladas. Los límites se reinician al cerrar el programa. No expone una API.
