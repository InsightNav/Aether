import requests
from utils import ISS_URL, ASTRO_URL, APOD_URL

#gets debug data if anything goes wrong
def _get(url):
    try:
        r = requests.get(url, timeout=5)
        return r.json() if r.status_code == 200 else None
    except:
        return None

# looks to find the iss really ;)
def get_iss_location():
    data = _get(ISS_URL)

    if not data or "iss_position" not in data:
        return ("N/A", "N/A")

    pos = data["iss_position"]
    return pos.get("latitude", "N/A"), pos.get("longitude", "N/A")

# looks up and sees whos in the space
def get_astronauts():
    data = _get(ASTRO_URL)
    return data["people"]

# daily astro news and image
def get_apod():
    data = _get(APOD_URL)

    if not data:
        return {
            "title": "Unavailable",
            "date": "N/A",
            "desc": "APOD service not reachable at the moment.",
            "url": ""
        }

    return {
        "title": data.get("title", "No Title"),
        "date": data.get("date", "Unknown"),
        "desc": data.get("explanation", "No description available"),
        "url": data.get("url", "")
    }

# this does not use any api this is just a list of events i wrote for future contributors you can update this if you like ;)
def get_events():
    return [
        "Artemis II • Crewed Lunar Mission",
        "Starlink • Satellite Deployment",
        "ISS • Resupply Mission"
    ]