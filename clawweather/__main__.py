import sys
import requests
import argparse

def get_location_coordinates(city_name):
    """Get latitude and longitude for a city name using Open-Meteo Geocoding API."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        if data["results"]:
            result = data["results"][0]
            return result["latitude"], result["longitude"], result["name"]
        else:
            return None, None, None
    except Exception as e:
        print(f"Error fetching location data: {e}")
        return None, None, None

def get_weather(latitude, longitude):
    """Get current weather for given latitude and longitude using Open-Meteo API."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
        "timezone": "auto"
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("current_weather", {})
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return {}

def main():
    parser = argparse.ArgumentParser(description="Get current weather for a location")
    parser.add_argument("location", nargs="?", help="City name (e.g., London, New York)")
    args = parser.parse_args()

    if not args.location:
        # If no location provided, ask for input
        city_name = input("Enter city name: ").strip()
        if not city_name:
            print("Error: No city name provided")
            sys.exit(1)
    else:
        city_name = args.location

    latitude, longitude, display_name = get_location_coordinates(city_name)
    if latitude is None:
        print(f"Error: Could not find location '{city_name}'")
        sys.exit(1)

    weather = get_weather(latitude, longitude)
    if not weather:
        print("Error: Could not retrieve weather data")
        sys.exit(1)

    # Format output
    temp = weather.get("temperature", "N/A")
    windspeed = weather.get("windspeed", "N/A")
    winddirection = weather.get("winddirection", "N/A")
    weathercode = weather.get("weathercode", "N/A")
    time = weather.get("time", "N/A")

    # Simple weather code mapping (basic)
    weather_desc = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        56: "Light freezing drizzle",
        57: "Dense freezing drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Slight snow fall",
        73: "Moderate snow fall",
        75: "Heavy snow fall",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }.get(weathercode, "Unknown")

    print(f"Weather in {display_name}:")
    print(f"  Temperature: {temp}°C")
    print(f"  Wind Speed: {windspeed} km/h")
    print(f"  Wind Direction: {winddirection}°")
    print(f"  Condition: {weather_desc}")
    print(f"  Time: {time}")

if __name__ == "__main__":
    main()