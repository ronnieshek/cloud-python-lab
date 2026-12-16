import os
import csv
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
    time = data["current"]["time"]
    temp = data["current"]["temperature_2m"]
    wind = data["current"]["wind_speed_10m"]
    status = feel(temp)
    print(f"London now: {temp}°C, wind {wind} km/h")
    print(f"Feels: {status}")

    file_exists = os.path.exists("weather_log.csv")

    with open("weather_log.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["time", "temperature_c", "wind_kmh", "feels"])
        writer.writerow([time, temp, wind, status])

    print(f"Saved: {time}, {temp}C, {status}")
