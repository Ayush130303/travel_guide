import requests
import os
from dotenv import load_dotenv

load_dotenv()


def create_distance_matrix(current_location, places):

    coordinates = []

    # Current location is always index 0
    coordinates.append([
        float(current_location.lon),
        float(current_location.lat)
    ])

    # Add selected places
    for place in places:
        coordinates.append([
            float(place.lon),
            float(place.lat)
        ])

    url = "https://api.openrouteservice.org/v2/matrix/driving-car"

    headers = {
        "Authorization": os.getenv("ors_api"),
        "Content-Type": "application/json"
    }

    body = {
        "locations": coordinates,
        "metrics": ["distance", "duration"]
    }

    response = requests.post(
        url,
        json=body,
        headers=headers
    )

    print("ORS STATUS:", response.status_code)

    response.raise_for_status()

    data = response.json()

    return data["distances"]

def create_route_geometry(route_points):

    coordinates = []

    for point in route_points:

        coordinates.append([
            float(point["lon"]),
            float(point["lat"])
        ])

    url = "https://api.openrouteservice.org/v2/directions/driving-car/geojson"

    headers = {
        "Authorization": os.getenv("ors_api"),
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": coordinates
    }

    response = requests.post(
        url,
        json=body,
        headers=headers
    )

    print("ORS ROUTE STATUS:", response.status_code)

    response.raise_for_status()

    data = response.json()

    return data["features"][0]["geometry"]["coordinates"]