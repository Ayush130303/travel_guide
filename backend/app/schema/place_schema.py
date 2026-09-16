from pydantic import BaseModel


class Location(BaseModel):
    lat: float
    lon: float


class Place(BaseModel):
    name: str
    lat: float
    lon: float


class RouteRequest(BaseModel):
    current_location: Location
    places: list[Place]