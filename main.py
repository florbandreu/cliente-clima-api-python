import requests

from api import obtener_coordenadas, obtener_clima

ciudad = input("Ingrese una ciudad: ")

datos = obtener_coordenadas(ciudad)

if "results" not in datos or not datos["results"]:
    print("Ciudad no encontrada.")
    exit()

resultado = datos["results"][0]

clima = obtener_clima(
    resultado["latitude"],
    resultado["longitude"]
)

clima_actual = clima["current"]

temperatura = clima_actual["temperature_2m"]
humedad = clima_actual["relative_humidity_2m"]
viento = clima_actual["wind_speed_10m"]

print("=" * 35)
print("        CLIMA ACTUAL")
print("=" * 35)

print(f"Ciudad: {resultado['name']}")
print(f"País: {resultado['country']}")

print(f"Temperatura: {temperatura} °C")
print(f"Humedad: {humedad}%")
print(f"Viento: {viento} km/h")