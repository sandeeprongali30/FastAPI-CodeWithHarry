from typing import Union

from fastapi import FastAPI, Request
from pymongo import MongoClient
from starlette.responses import HTMLResponse
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

conn = MongoClient("mongodb+srv://sandeeprongali:mongodb123@fastapi-mongodb.ncqwqrp.mongodb.net")

@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = conn.notes.notes.find({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "_id": doc["_id"],
            "notes": doc["notes"]
        })
    return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})

# @app.get("/")
# def read_root():
#     return {"Hello": "World"}
#
#
# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: Union[str, None] = None):
#     return {"item_id": item_id, "q": q}