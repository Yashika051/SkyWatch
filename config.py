import os
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CREDENTIALS_FILE = BASE_DIR / "credentials.json"

with open(CREDENTIALS_FILE, "r") as f:
    credentials = json.load(f)

OPENSKY_CLIENT_ID = credentials["clientId"]
OPENSKY_CLIENT_SECRET = credentials["clientSecret"]

OPENSKY_BASE_URL = "https://opensky-network.org/api"

# Delhi airport coordinates
DELHI_LAT = 28.5562
DELHI_LON = 77.1000

# Area around Delhi
LAT_MIN = 27.5
LAT_MAX = 29.5
LON_MIN = 76.0
LON_MAX = 78.5