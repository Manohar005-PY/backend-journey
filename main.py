from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import json

class Item(BaseModel):
    id:int
    name:str
    price:float

class ItemCreate(BaseModel):
    name:str = Field(min_length=3, max_length=50)
    price:float = Field(gt=0)

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None

def save_data():
    with open("data.json", "w") as f:
        json.dump(data,f, indent=4)

app = FastAPI()

with open("data.json") as f:
    data = json.load(f)

@app.get("/items")
def get_items():
    return data["items"]

@app.get("/items/{items_id}")
def get_item(items_id: int):
    for item in data["items"]:
        if item["id"] == items_id:
            return item
    raise HTTPException(status_code=404, detail="Item Not Found")

@app.post("/items", status_code=201)
def create_item(item:ItemCreate):
    new_item = {
        "id": max([item["id"] for item in data["items"]], default=0) + 1,
        "name": item.name,
        "price": item.price
    }
    data["items"].append(new_item)
    save_data()
    return new_item

@app.put("/items/{item_id}")
def update_item(item_id:int, item:ItemUpdate):
    for index, item_data in enumerate(data["items"]):
        if item_data["id"] == item_id:
            updated_item = {
                "id": item_id,
                "name": item.name,
                "price": item.price
            }
            item_data.update(updated_item)
            save_data()
            return data["items"]
    raise HTTPException(status_code=404, detail="Item Not Found")

@app.patch("/items/{item_id}")
def patch_item(item_id:int, item:ItemUpdate):
    for index, item_data in enumerate(data["items"]):
        if item_data["id"] == item_id:
            updates = item.model_dump(exclude_unset=True)
            item_data.update(updates)
            save_data()
            return item_data
    raise HTTPException(status_code=404, detail="Item Not Found")

@app.delete("/items/{item_id}")
def delete_item(item_id:int):
    for index, item_data in enumerate(data["items"]):
        if item_data["id"] == item_id:
            deleted_item = data["items"].pop(index)
            save_data()
            return deleted_item
    raise HTTPException(status_code=404, detail="Item Not Found")

