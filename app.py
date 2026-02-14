from flask import Flask, render_template, request, jsonify
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


def fetch_weather(city: str):
    """Fetch weather from OpenWeatherMap and return (data, status_code).

    Data is a dict for success or error info for failures.
    """
    api_key = os.getenv('OPENWEATHER_API_KEY')
    if not api_key:
        return {"error": "API key missing. Set OPENWEATHER_API_KEY in .env."}, 503

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        resp = requests.get(url, params=params, timeout=7)
        # Map common provider status codes to clearer messages
        if resp.status_code == 401:
            return {"error": "Unauthorized: invalid or inactive API key."}, 401
        if resp.status_code == 404:
            return {"error": "City not found."}, 404
        resp.raise_for_status()
        data = resp.json()
        weather = {
            "city": f"{data.get('name')}, {data.get('sys', {}).get('country')}",
            "temp": data.get('main', {}).get('temp'),
            "description": data.get('weather', [{}])[0].get('description'),
            "icon": data.get('weather', [{}])[0].get('icon'),
        }
        return weather, 200
    except requests.RequestException as e:
        return {"error": f"Network or API error: {e}"}, 502
    except ValueError:
        return {"error": "Invalid response from provider."}, 502


@app.route('/', methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = ""
    if request.method == 'POST':
        city = (request.form.get('city') or '').strip()
        if not city:
            error = 'Please enter a city name.'
        else:
            result, status = fetch_weather(city)
            if status != 200:
                error = result.get('error', 'Unknown error')
            else:
                weather = result
    return render_template('index.html', weather=weather, error=error, city=city)


@app.route('/api/weather')
def api_weather():
    city = (request.args.get('city') or '').strip()
    if not city:
        return jsonify({"error": "Query parameter 'city' is required."}), 400
    data, status = fetch_weather(city)
    return jsonify(data), status


if __name__ == '__main__':
    app.run(debug=True)
