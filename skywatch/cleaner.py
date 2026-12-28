import pandas as pd


def clean_flights(states):
    columns = [
        "icao24", "callsign", "origin_country",
        "time_position", "last_contact",
        "longitude", "latitude", "baro_altitude",
        "on_ground", "velocity", "true_track",
        "vertical_rate", "sensors", "geo_altitude",
        "squawk", "spi", "position_source"
    ]

    df = pd.DataFrame(states, columns=columns)

    df["callsign"] = df["callsign"].str.strip()

    df = df.dropna(subset=["latitude", "longitude"])

    return df