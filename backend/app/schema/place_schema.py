from pydantic import BaseModel

class place(BaseModel):
    name:str
    lat:float
    lon:float

class RouteRequest(BaseModel):
    places:list[place]