# Gestor de Tickets de Ingeniería

Aplicación de consola en Python para gestionar tickets de mantenimiento
de un hotel: registrar, completar y reportar tickets de ingeniería.

## Funciones

- Registrar tickets con habitación, problema y prioridad (Normal / Alta)
- Completar tickets por número de habitación
- Listado de tickets con marca de urgencia
- Reporte final con Pandas (por estado y por prioridad) y exportación a CSV
- Registro de actividad con logging (pantalla y archivo gestor.log)
- Datos persistentes en SQLite

## Requisitos

- Python 3.10 o superior
- Las dependencias de requirements.txt

## Instalación y uso

    python3 -m venv entorno
    source entorno/bin/activate
    pip install -r requirements.txt
    python3 app.py

## Pruebas

    pytest -v

## Estructura

- app.py — programa principal (menú interactivo y reporte)
- base_datos.py — capa de datos SQLite
- test_base_datos.py — pruebas automáticas con pytest

## Autor

Ereddy Marmolejos — proyecto final del curso de Python.
