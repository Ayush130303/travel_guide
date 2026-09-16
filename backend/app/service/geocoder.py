
import requests


BASE_URL = "https://nominatim.openstreetmap.org/search"


def search_place(query: str):

    params = {
        "q": query,
        "format": "json",
        "limit": 5,
        "countrycodes": "in"
    }

    headers = {
        "User-Agent": "AI-Travel-Planner/1.0"
    }


    response = requests.get(
        BASE_URL,
        params=params,
        headers=headers,
        timeout=10
    )


    print("NOMINATIM STATUS:", response.status_code)
    print("NOMINATIM RESPONSE:", response.text[:500])


    if response.status_code != 200:
        return []


    data = response.json()


    places = []


    for place in data:

        places.append({
            "name": place["display_name"],
            "lat": float(place["lat"]),
            "lon": float(place["lon"])
        })


    return places

