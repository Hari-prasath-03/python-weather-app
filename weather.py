from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()

def get_current_weather(city="salem"):
    request_url = f'https://api.openweathermap.org/data/2.5/weather?&appid={os.getenv("OPENWEATHER_API_KEY")}&q={city}&units=imperial'
    weather_data = requests.get(request_url).json()
    return weather_data

if __name__ == "__main__":
    city = input("\n Enter a city name: ")
    current_weather = get_current_weather(city=city)
    print("\n")
    pprint(current_weather)