"""Run a simple smoke test by calling the app.fetch_weather() function.

This script loads `.env` (if present) and calls the backend helper directly
so you can verify the API behavior without running the HTTP server.
"""
from dotenv import load_dotenv
import os
import importlib

load_dotenv()

import app
importlib.reload(app)

def run(city='London'):
    print('OPENWEATHER_API_KEY set:', bool(os.getenv('OPENWEATHER_API_KEY')))
    data, status = app.fetch_weather(city)
    print('STATUS:', status)
    print(data)

if __name__ == '__main__':
    import sys
    city = sys.argv[1] if len(sys.argv) > 1 else 'London'
    run(city)
