from fastapi import APIRouter
from service.geocoder import search_place

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(query: str):

    result = search_place(query)

    return result