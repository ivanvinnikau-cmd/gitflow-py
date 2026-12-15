import pytest
from fastapi.testclient import TestClient

from app.main import app, store

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store() -> None:
    store._items.clear()


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_items_flow() -> None:
    create_resp = client.post("/items", json={"name": "Keyboard", "price": 49.99})
    assert create_resp.status_code == 201
    assert create_resp.json() == {"name": "Keyboard", "price": 49.99}

    list_resp = client.get("/items")
    assert list_resp.status_code == 200
    assert list_resp.json() == {
        "items": [{"name": "Keyboard", "price": 49.99}],
        "total_value": 49.99,
    }


def test_create_item_validation_error() -> None:
    response = client.post("/items", json={"name": "", "price": -5})
    assert response.status_code == 422
