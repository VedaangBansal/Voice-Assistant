import requests
from config import OPENWEATHER_API_KEY

def get_weather(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        print(data)  # DEBUG

        if response.status_code == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]

            return f"{city} temperature is {temp} degree Celsius with {desc}"

        return data.get("message", "Weather API error")

    except Exception as e:
        return str(e)