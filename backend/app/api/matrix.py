
from fastapi import APIRouter, HTTPException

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
    # Create distance matrix
    # --------------------------------

    try:
        dist_matrix = create_distance_matrix(
            current_location,
            places
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        print("DISTANCE MATRIX ERROR:", e)

        raise HTTPException(
            status_code=500,
            detail="Failed to create distance matrix."
        )

    print("\nDistance Matrix:")

    for row in dist_matrix:
        print(row)

    # --------------------------------
    # Check for None values
    # --------------------------------

    for i in range(len(dist_matrix)):
        for j in range(len(dist_matrix[i])):
            if dist_matrix[i][j] is None:
                print(
                    f"WARNING: No route between "
                    f"location {i} and location {j}"
                )

    # --------------------------------
    # Run TSP
    # --------------------------------

    try:
        route, dist = tsp(dist_matrix)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        print("TSP ERROR:", e)

        raise HTTPException(
            status_code=500,
            detail="Failed to optimize route."
        )

    print("\nRoute:", route)
    print("Distance:", dist)

    # --------------------------------
    # Convert route indexes to places
    # --------------------------------

    route_points = []

    for index in route:

        if index == 0:
            route_points.append({
                "name": "Current Location",
                "lat": float(current_location.lat),
                "lon": float(current_location.lon)
            })

        else:
            place = places[index - 1]

            route_points.append({
                "name": place.name,
                "lat": float(place.lat),
                "lon": float(place.lon)
            })

    # --------------------------------
    # Print route points
    # --------------------------------

    print("\nRoute Points:")

    for point in route_points:
        print(point)

    # --------------------------------
    # Create route geometry
    # --------------------------------

    try:
        geometry = create_route_geometry(route_points)

    except Exception as e:
        print("ROUTE GEOMETRY ERROR:", e)

        raise HTTPException(
            status_code=500,
            detail="Failed to create route geometry."
        )

    # --------------------------------
    # Generate AI advice
    # --------------------------------

    # llm.py handles OpenAI errors internally.
    # AI failure should not stop the route response.

    ai_response = generate_route_advice(
        route_points,
        dist
    )

    print("\nAI Response:")
    print(ai_response)

    # --------------------------------
    # Print selected locations
    # --------------------------------

    print("\nSelected locations:")

    print(
        "0 - Current Location:",
        current_location.lat,
        current_location.lon
    )

    for i, place in enumerate(places):
        print(
            i + 1,
            "-",
            place.name,
            "| lat:",
            place.lat,
            "| lon:",
            place.lon
        )

    # --------------------------------
    # Return response
    # --------------------------------

    return {
        "route": route,
        "total_distance": dist,
        "route_points": route_points,
        "geometry": geometry,
        "ai": ai_response
    }