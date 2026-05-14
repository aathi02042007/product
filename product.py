from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"success": True}

@app.get("/product/{id}")
def product(id:int):
    return {"product_id":id}

class Book(BaseModel):
    title: str
    author: str
    price: int

@app.post("/book")
def book(book:Book):
    return {
        "detail": "Book",
        "data": book
    }