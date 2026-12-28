import time
from datetime import datetime, timezone
import httpx
from pathlib import Path
from skywatch.cleaner import clean_flights
from config import OPENSKY_CLIENT_ID, OPENSKY_CLIENT_SECRET

AUTH_URL = "https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token"


def get_access_token():
    response = httpx.post(
        AUTH_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": OPENSKY_CLIENT_ID,
            "client_secret": OPENSKY_CLIENT_SECRET
        },
        timeout=20.0
    )

    response.raise_for_status()

    token_data = response.json()

    return token_data["access_token"]


def get_flights():
    token = get_access_token()

    url = "https://opensky-network.org/api/states/all"

    params = {
        "lamin": 27.5,
        "lamax": 29.5,
        "lomin": 76.0,
        "lomax": 78.5
    }

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = httpx.get(
        url,
        params=params,
        headers=headers,
        timeout=30.0
    )

    response.raise_for_status()

    return response.json()


def collect_and_save():
    data = get_flights()
    states = data.get("states") or []

    df = clean_flights(states)

    folder = Path(__file__).resolve().parent.parent / "data" / "raw"
    folder.mkdir(parents=True, exist_ok=True)

    filename = folder / f"flights_{data['time']}.csv"
    df.to_csv(filename, index=False)

    print(f"Saved {len(df)} aircraft to {filename}")

    return df


def run_collector(interval=60):
    print("SkyWatch continuous collector started!")
    print(f"Collection interval: {interval} seconds")
    print("Press Ctrl + C to stop.\n")

    try:
        while True:
            try:
                now = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

                df = collect_and_save()

                print(f"[{now}] Collection completed: {len(df)} aircraft")

            except Exception as e:
                print(f"Collection error: {e}")

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nSkyWatch collector stopped.")