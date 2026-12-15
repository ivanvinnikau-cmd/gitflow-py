import pytest

from app.service import ItemStore


def test_add_and_total_items() -> None:
    store = ItemStore()
    store.add_item("  Notebook  ", 12.5)
    store.add_item("Pen", 2.35)

    items = store.list_items()
    assert len(items) == 2
    assert items[0].name == "Notebook"
    assert store.total_value() == 14.85


def test_reject_empty_name() -> None:
    store = ItemStore()
    with pytest.raises(ValueError, match="cannot be empty"):
        store.add_item("   ", 10.0)


def test_reject_negative_price() -> None:
    store = ItemStore()
    with pytest.raises(ValueError, match="cannot be negative"):
        store.add_item("Book", -1.0)
