from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products():
    # TODO: replace with real DB query once Product model + session wiring lands
    return []
