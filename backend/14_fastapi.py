"""14 - FastAPI Fundamentals.

Run:
    pip install fastapi uvicorn
    uvicorn backend.14_fastapi:app --reload
Interactive Docs:
    http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Python Practice API")


class Item(BaseModel):
    name: str
    price: float = Field(gt=0)


items: dict[int, Item] = {}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items")
def list_items():
    return {"count": len(items), "items": items}


@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"id": item_id, "item": item}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "item": items[item_id]}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"deleted": item_id}
