import requests

def obtener_coordenadas(ciudad):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    parametros = {
        "name": ciudad,
        "count": 1,
        "language": "es",
        "format": "json"
    }

    respuesta = requests.get(url, params=parametros)

    return respuesta.json()



def obtener_clima(latitud, longitud):

    url = "https://api.open-meteo.com/v1/forecast"

    parametros = {
        "latitude": latitud,
        "longitude": longitud,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "wind_speed_10m"
        ]
    }

    respuesta = requests.get(url, params=parametros)

    return respuesta.json()