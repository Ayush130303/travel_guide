import requests
import os
from dotenv import load_dotenv

load_dotenv()


# New ORS API base URL
ORS_BASE_URL = "https://api.heigit.org/openrouteservice/v2"

ORS_MATRIX_URL = (
    f"{ORS_BASE_URL}/matrix/driving-car"
)

ORS_SNAP_URL = (
    f"{ORS_BASE_URL}/snap/driving-car"
)

ORS_ROUTE_URL = (
    f"{ORS_BASE_URL}/directions/driving-car/geojson"
)


def get_headers():

    api_key = os.getenv("ors_api")

    if not api_key:
        raise ValueError(
            "ORS API key not found. "
            "Check your .env file."
        )

    return {
        "Authorization": api_key,
        "Content-Type": "application/json"
    }


def snap_locations(coordinates):

    """
    Snap coordinates to the nearest drivable road.
    """

    headers = get_headers()

    body = {
        "locations": coordinates,
        "radius": 2000
    }

    response = requests.post(
        ORS_SNAP_URL,
        json=body,
        headers=headers,
        timeout=30
    )

    print("\nORS SNAP STATUS:", response.status_code)

    response.raise_for_status()

    data = response.json()

    print("\nSNAP RESPONSE:")
    print(data)

    return data


def create_distance_matrix(current_location, places):

    # --------------------------------
    # Original coordinates
    # --------------------------------

    coordinates = []

    # Current location
    coordinates.append([
        float(current_location.lon),
        float(current_location.lat)
    ])

    # Places
    for place in places:

        coordinates.append([
            float(place.lon),
            float(place.lat)
        ])

    print("\nOriginal Coordinates:")

    for i, coordinate in enumerate(coordinates):

        if i == 0:
            name = "Current Location"
        else:
            name = places[i - 1].name

        print(
            i,
            "-",
            name,
            "->",
            coordinate
        )

    # --------------------------------
    # Snap coordinates to roads
    # --------------------------------

    snap_response = snap_locations(coordinates)

    snapped_locations = snap_response.get(
        "locations"
    )

    if not snapped_locations:

        raise ValueError(
            "ORS Snap API did not return locations."
        )

    # --------------------------------
    # Build snapped coordinates
    # --------------------------------

    snapped_coordinates = []

    for i, location in enumerate(snapped_locations):

        if location is None:

            if i == 0:
                name = "Current Location"
            else:
                name = places[i - 1].name

            raise ValueError(
                f"Could not find a drivable road near: {name}"
            )

        # ORS snap returns coordinate information
        # depending on the API response format.

        if isinstance(location, dict):

            coordinate = location.get(
                "location"
            )

        else:

            coordinate = location

        if not coordinate:

            if i == 0:
                name = "Current Location"
            else:
                name = places[i - 1].name

            raise ValueError(
                f"Could not snap location: {name}"
            )

        snapped_coordinates.append([
            float(coordinate[0]),
            float(coordinate[1])
        ])

    # --------------------------------
    # Print snapped coordinates
    # --------------------------------

    print("\nSnapped Coordinates:")

    for i, coordinate in enumerate(
        snapped_coordinates
    ):

        if i == 0:
            name = "Current Location"
        else:
            name = places[i - 1].name

        print(
            i,
            "-",
            name,
            "->",
            coordinate
        )

    # --------------------------------
    # Matrix request
    # --------------------------------

    headers = get_headers()

    body = {
        "locations": snapped_coordinates,
        "metrics": [
            "distance",
            "duration"
        ]
    }

    response = requests.post(
        ORS_MATRIX_URL,
        json=body,
        headers=headers,
        timeout=30
    )

    print(
        "\nORS MATRIX STATUS:",
        response.status_code
    )

    response.raise_for_status()

    data = response.json()

    if "distances" not in data:

        raise ValueError(
            f"ORS did not return distances: {data}"
        )

    distances = data["distances"]

    # --------------------------------
    # Print matrix
    # --------------------------------

    print("\nDistance Matrix:")

    for row in distances:
        print(row)

    # --------------------------------
    # Check for None
    # --------------------------------

    for i in range(len(distances)):

        for j in range(len(distances[i])):

            if distances[i][j] is None:

                if i == 0:
                    name_i = "Current Location"
                else:
                    name_i = places[i - 1].name

                if j == 0:
                    name_j = "Current Location"
                else:
                    name_j = places[j - 1].name

                raise ValueError(
                    "ORS could not calculate route "
                    f"from '{name_i}' to '{name_j}'."
                )

    return distances


def create_route_geometry(route_points):

    coordinates = []

    for point in route_points:

        coordinates.append([
            float(point["lon"]),
            float(point["lat"])
        ])

    print("\nRoute coordinates:")

    for i, coordinate in enumerate(coordinates):

        print(
            i,
            "->",
            coordinate
        )

    headers = get_headers()

    body = {
        "coordinates": coordinates
    }

    response = requests.post(
        ORS_ROUTE_URL,
        json=body,
        headers=headers,
        timeout=30
    )

    print(
        "\nORS ROUTE STATUS:",
        response.status_code
    )

    response.raise_for_status()

    data = response.json()

    if (
        "features" not in data
        or not data["features"]
    ):

        raise ValueError(
            f"ORS did not return route geometry: {data}"
        )

    return data[
        "features"
    ][0][
        "geometry"
    ][
        "coordinates"
    ]