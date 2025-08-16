from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)

@app.route("/")
def get_home():
    return render_template("index.html")

@app.route("/weather")
def get_weather():
    city = request.args.get("city")
    weather_data = get_current_weather(city)
    
    if not weather_data['cod'] == 200:
        return render_template("city_not_found.html")
    
    return render_template(
        "weather.html",
        title=f"{weather_data['name']}'s Weather",
        heading=f"Current Weather of {weather_data['name']}",
        lat=weather_data['coord']['lat'], 
        lon=weather_data['coord']['lon'],
        status=weather_data['weather'][0]['description'],
        temperature=round(weather_data['main']['temp']),
        feels_like=round(weather_data['main']['feels_like']),
        humidity=weather_data['main']['humidity'],
        wind_speed=round(weather_data['wind']['speed'], 1)
    )

if __name__ == "__main__":
    serve(app=app, host="0.0.0.0", port=8000)