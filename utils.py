from datetime import datetime
import requests

ISS_URL = "http://api.open-notify.org/iss-now.json"
ASTRO_URL = "http://api.open-notify.org/astros.json"
APOD_URL = "https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY"


def get_my_location():
    try:
        data = requests.get("http://ip-api.com/json", timeout=5).json()
        return float(data["lat"]), float(data["lon"])
    except:
        return 51.5074, -0.1278 # not my location ;) really 


def format_time(ts):  # you can add it to add features that uses it when contributing
    return datetime.fromtimestamp(int(ts)).strftime("%H:%M:%S")