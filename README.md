# Flask Weather Lookup

Simple Flask app to enter a city and show current weather using OpenWeatherMap.

Setup

1. Create a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Add your OpenWeatherMap API key to `.env`:

```
OPENWEATHER_API_KEY=your_key_here
```

4. Run the app:

```powershell
python app.py
```

Open http://127.0.0.1:5000/ in your browser.
