import requests


def feel(temp):
    if temp < 5:
        return "COLD"
    elif temp <= 15:
        return "MILD"
    else:
        return "WARM"


url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 51.5072,
    "longitude": -0.1276,
    "current": "temperature_2m,wind_speed_10m"
}

try:
    response = requests.get(url, params=params, timeout=10)
    print(response.status_code)
    response.raise_for_status()
    data = response.json()
except requests.exceptions.RequestException:
    print("Could not reach the weather service.")
else:
    temp = data["current"]["temperature_2m"]
    wind = data["current"]["wind_speed_10m"]
    print(f"London now: {temp}°C, wind {wind} km/h")
    print(f"Feels: {feel(temp)}")
