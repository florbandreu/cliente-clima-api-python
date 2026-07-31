# Cliente de Clima con Python

Proyecto desarrollado en Python que consume una API REST para consultar el clima actual de cualquier ciudad.

## Funcionalidades

- Buscar una ciudad.
- Obtener sus coordenadas mediante una API de geolocalización.
- Consultar el clima actual usando esas coordenadas.
- Mostrar:
  - Ciudad
  - País
  - Temperatura
  - Humedad
  - Velocidad del viento
- Validación cuando la ciudad no existe.

## Tecnologías

- Python 3
- Requests
- APIs REST
- JSON

## APIs utilizadas

- Open-Meteo Geocoding API
- Open-Meteo Weather API

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py
```

## Ejemplo

```
===================================
        CLIMA ACTUAL
===================================

Ciudad: Buenos Aires
País: Argentina

Temperatura: 14.2 °C
Humedad: 84%
Viento: 16.9 km/h
```