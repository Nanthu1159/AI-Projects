import fastapi
from fastapi import FastAPI


app = FastAPI()
items = []

#create a list of dictionaries to store the items based on the following format
#{
#    "item_name" : "mobile",
#    "brand" : "samsung",
#    "model"  : "S25 Ultra",
#    "colour" : "Grey"
#}

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI application!"}

@app.post("/items/")
def create_item(item: dict):
    # Add the item to the list of items and assign an ID to the item based on its index in the list
    item_id = len(items)
    item["id"] = item_id +1
    items.append(item)
    return {"item": items[item_id]}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict):
    if item_id < len(items):
        items[item_id] = item
        return {"item": items[item_id]}
    else:
        return {"error": "Item not found"}  

@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id < len(items):
        return {"item": items[item_id]}
    else:
        return {"error": "Item not found"}
    
@app.get("/items/")
def read_items():
    return {"items": items}
