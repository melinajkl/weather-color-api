from fastapi import APIRouter

router = APIRouter()

@router.get("/scheme")
def get_scheme():
    return get_scheme()