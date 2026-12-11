from typing import Annotated

from fastapi import Depends

from app.repositories.item_repository import ItemRepository
from app.services.item_service import ItemService

_item_repository = ItemRepository()


def get_item_service() -> ItemService:
    return ItemService(_item_repository)


ItemServiceDep = Annotated[ItemService, Depends(get_item_service)]
