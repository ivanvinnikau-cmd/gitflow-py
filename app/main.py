from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.service import ItemStore

app = FastAPI(title="Demo Service")
store = ItemStore()


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., ge=0)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/items")
def get_items() -> dict[str, object]:
    items = [{"name": i.name, "price": i.price} for i in store.list_items()]
    return {"items": items, "total_value": store.total_value()}


@app.post("/items", status_code=201)
def create_item(payload: ItemCreate) -> dict[str, object]:
    try:
        item = store.add_item(payload.name, payload.price)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"name": item.name, "price": item.price}
