from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "148f75393a39b1b6ad99ec2f1de0c6df"  # 🔑 Mee OpenWeather API key

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error_message = None

    if request.method == "POST":
        city = request.form.get("city")
        if city:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()

            if response.status_code == 200 and data.get("cod") == 200:
                weather_data = {
                    "city": data["name"],
                    "country": data["sys"]["country"],
                    "temperature": data["main"]["temp"],
                    "humidity": data["main"]["humidity"],   # ✅ Humidity added
                    "description": data["weather"][0]["description"].title(),
                    "icon": data["weather"][0]["icon"]
                }
            else:
                error_message = "⚠️ City not found! Please try again."

    return render_template("index.html", weather=weather_data, error=error_message)


if __name__ == "__main__":
    app.run(debug=True)
