import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


client = OpenAI(
    api_key=os.getenv("openai_api")
)


def generate_route_advice(route_points, total_distance):

    places = []

    for point in route_points:

        places.append(point["name"])


    distance_km = round(total_distance / 1000, 2)


    prompt = f"""
You are an AI travel assistant.

The user has selected a set of places and the routing system has already calculated
the optimal driving route.

Do NOT calculate or change the route.

The confirmed route is:

{" -> ".join(places)}

Total driving distance:
{distance_km} km

Give useful travel advice based ONLY on this route.

Return exactly this JSON structure:

{{
    "route_summary": "A short explanation of the route.",
    "tips": [
        "travel tip 1",
        "travel tip 2",
        "travel tip 3"
    ],
    "recommendations": [
        {{
            "name": "place name",
            "reason": "why the user may want to visit it"
        }},
        {{
            "name": "place name",
            "reason": "why the user may want to visit it"
        }}
    ]
}}

Keep the response concise and useful.

Do not provide coordinates.
Do not invent distances.
Do not modify the confirmed route.
"""


    response = client.responses.create(
        model="gpt-5.6-luna",
        input=prompt
    )


    return response.output_text

