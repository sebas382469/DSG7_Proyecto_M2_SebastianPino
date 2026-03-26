import requests


def extract():
    """
    Extrae la data desde la API de países de América.
    """
    url = "https://restcountries.com/v3.1/region/America"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error en la extracción: {e}")
        return []