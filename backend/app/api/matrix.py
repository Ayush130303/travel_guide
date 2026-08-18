from fastapi import APIRouter
from schema.place_schema import RouteRequest
from service.distance import create_distance_matrix
from service.tsp import tsp

router=APIRouter()

@router.post("/optimize-route")
def travel_planner(request:RouteRequest):

    # print(f"recived places:{request.places}")
    # for p in request.places:
    #     print(p.name, p.lat, p.lon)

    places=request.places
    dist_matrix=create_distance_matrix(places)
    route,dist=tsp(dist_matrix)

    # for row in dist_matrix:
    #     print(row)
    print(route,dist)

    return {
        "distance_matrix": dist_matrix
    }