from fastapi import APIRouter

from app.dependencies import ItemServiceDep
from app.schemas.item import Item, ItemCreate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("")
def list_items(service: ItemServiceDep, max_price: float | None = None) -> list[Item]:
    return service.list_items(max_price)


@router.get("/{item_id}")
def get_item(item_id: int, service: ItemServiceDep) -> Item:
    return service.get_item(item_id)


@router.post("", status_code=201)
def create_item(data: ItemCreate, service: ItemServiceDep) -> Item:
    return service.create_item(data)
