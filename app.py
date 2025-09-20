from flask import Flask, request, render_template_string
import requests, os

app = Flask(__name__)

API_KEY = os.getenv("OPENWEATHER_API_KEY", "YOUR_API_KEY")  # from env

HTML = """
<!doctype html>
<title>Weather App</title>
<h2>Check Weather</h2>
<form method="post">
  <input type="text" name="city" placeholder="Enter city">
  <input type="submit" value="Get Weather">
</form>
{% if weather %}
  <h3>Weather in {{ city }}</h3>
  <p>Temperature: {{ weather['main']['temp'] }} °C</p>
  <p>Condition: {{ weather['weather'][0]['description'] }}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    city = None
    if request.method == "POST":
        city = request.form["city"]
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        r = requests.get(url)
        if r.status_code == 200:
            weather = r.json()
    return render_template_string(HTML, weather=weather, city=city)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)   # run on port 80 inside container

