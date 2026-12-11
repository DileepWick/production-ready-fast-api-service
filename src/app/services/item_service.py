from app.exceptions import ItemNotFoundError
from app.repositories.item_repository import ItemRepository
from app.schemas.item import Item, ItemCreate


class ItemService:
    def __init__(self, repository: ItemRepository) -> None:
        self._repository = repository

    def list_items(self, max_price: float | None = None) -> list[Item]:
        items = self._repository.list_all()
        if max_price is None:
            return items
        return [item for item in items if item.price <= max_price]

    def get_item(self, item_id: int) -> Item:
        item = self._repository.get(item_id)
        if item is None:
            raise ItemNotFoundError(item_id)
        return item

    def create_item(self, data: ItemCreate) -> Item:
        return self._repository.add(data)
