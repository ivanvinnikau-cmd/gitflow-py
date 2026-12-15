from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float


class ItemStore:
    def __init__(self) -> None:
        self._items: list[Item] = []

    def add_item(self, name: str, price: float) -> Item:
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Item name cannot be empty")
        if price < 0:
            raise ValueError("Price cannot be negative")

        item = Item(name=cleaned_name, price=round(price, 2))
        self._items.append(item)
        return item

    def list_items(self) -> list[Item]:
        return list(self._items)

    def total_value(self) -> float:
        return round(sum(item.price for item in self._items), 2)
