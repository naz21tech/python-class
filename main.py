from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    text: str
    is_done: bool = False

toDoList = []


@app.get("/items", response_model=list[Item])
def getList():
    return toDoList


@app.post("/items")
def addItem(item: Item):
    toDoList.append(item)
    return {"item added": item}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    toDoList.pop(item_id)
    return {"Item deleted": item_id}


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id:int, item:Item):
    toDoList[item_id] = item  
    return item


