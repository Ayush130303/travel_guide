
from fastapi import APIRouter

from schema.place_schema import RouteRequest

from service.distance_ors import (
    create_distance_matrix,
    create_route_geometry
)

from service.tsp import tsp

from service.llm import generate_route_advice


router = APIRouter()


@router.post("/optimize-route")
def travel_planner(request: RouteRequest):

    places = request.places
    current_location = request.current_location


    # --------------------------------
    # STEP 1: Create distance matrix
    # --------------------------------

    dist_matrix = create_distance_matrix(
        current_location,
        places
    )


    print("Distance Matrix:")

    for row in dist_matrix:
        print(row)


    # --------------------------------
    # STEP 2: Find optimized route
    # --------------------------------

    route, dist = tsp(dist_matrix)


    print("Route:", route)
    print("Distance:", dist)


    # --------------------------------
    # STEP 3: Convert route indexes
    # into actual places
    # --------------------------------

    route_points = []


    for index in route:

        if index == 0:

            route_points.append({
                "name": "Current Location",
                "lat": current_location.lat,
                "lon": current_location.lon
            })

        else:

            place = places[index - 1]

            route_points.append({
                "name": place.name,
                "lat": place.lat,
                "lon": place.lon
            })


    print("Route Points:")

    for point in route_points:
        print(point)


    # --------------------------------
    # STEP 4: Get actual road geometry
    # from OpenRouteService
    # --------------------------------

    geometry = create_route_geometry(route_points)


    # --------------------------------
    # STEP 5: Ask LLM for travel advice
    # --------------------------------

    ai_response = generate_route_advice(
        route_points,
        dist
    )


    print("AI Response:")
    print(ai_response)


    # --------------------------------
    # STEP 6: Return everything
    # --------------------------------

    return {

        "route": route,

        "total_distance": dist,

        "route_points": route_points,

        "geometry": geometry,

        "ai": ai_response

    }

