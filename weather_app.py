import requests

# 🔑 Replace with your actual OpenWeather API key
API_KEY = "421111896810292f4deb512bfd4fd28b"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"   # metric = Celsius
    }
    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            city_name = data.get("name")
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            weather = data["weather"][0]["description"]

            print("\n✅ Weather Report:")
            print(f"📍 City        : {city_name}")
            print(f"🌡 Temperature : {temp}°C (feels like {feels_like}°C)")
            print(f"💧 Humidity    : {humidity}%")
            print(f"☁ Condition   : {weather.capitalize()}")
        else:
            print(f"⚠ Error: {data.get('message', 'Unknown error')}")
    except Exception as e:
        print(f"⚠ Failed to fetch data: {e}")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
