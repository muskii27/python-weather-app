
import requests


def get_weather_description(code):

    weather = {
        0: "Clear Sky - Sunny",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast - Cloudy",
        45: "Foggy",
        48: "Foggy",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Heavy Drizzle",
        61: "Light Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Light Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Heavy Rain Showers",
        95: "Thunderstorm"
    }

    return weather.get(code, "Unknown Weather")


print("================================")
print("       WEATHER APPLICATION")
print("================================")

city = input("Enter city name: ")

try:
    geo_url = (
        "https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1&language=en&format=json"
    )

    response = requests.get(geo_url, timeout=15)
    response.raise_for_status()
    data = response.json()

    if "results" in data and data["results"]:

        location = data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather_url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}&longitude={longitude}"
            "&current=temperature_2m,relative_humidity_2m,"
            "wind_speed_10m,weather_code"
        )

        weather_response = requests.get(weather_url, timeout=15)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]

        description = get_weather_description(
            current["weather_code"]
        )

        print("\n========== WEATHER REPORT ==========")
        print("City:", location["name"])
        print("Country:", location.get("country", "Unknown"))
        print("Temperature:", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")
        print("Weather:", description)
        print("====================================")

    else:
        print("City not found. Please enter a valid city.")

except requests.exceptions.RequestException:
    print("Internet connection or weather service error.")

except (KeyError, ValueError, TypeError):
    print("Unable to read weather data. Please try again.")