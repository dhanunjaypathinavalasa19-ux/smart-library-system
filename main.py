from fastapi import FastAPI
import json
import os
from datetime import datetime, timedelta

app = FastAPI()

FILE = "books.json"

def load_books():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return []

def save_books(books):
    with open(FILE, "w") as f:
        json.dump(books, f, indent=2)

@app.get("/books")
def get_books():
    return load_books()

@app.post("/add_book")
def add_book(title: str, author: str, book_type: str = "normal"):
    books = load_books()
    new_id = max([b.get("id", 0) for b in books], default=0) + 1
    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "book_type": book_type,
        "available": True,
        "issued_to": "",
        "due_date": ""
    }
    books.append(new_book)
    save_books(books)
    return {"message": "Book Added!", "book": new_book}

@app.post("/issue/{book_id}")
def issue_book(book_id: int, student: str):
    books = load_books()
    for b in books:
        if b.get("id") == book_id:
            b["available"] = False
            b["issued_to"] = student
            b["due_date"] = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
            save_books(books)
            return {"message": "Issued!", "book": b}
    return {"error": "Book Not Found"}

@app.post("/return/{book_id}")
def return_book(book_id: int):
    books = load_books()
    for b in books:
        if b.get("id") == book_id:
            b["available"] = True
            b["issued_to"] = ""
            b["due_date"] = ""
            save_books(books)
            return {"message": "Returned!", "fine": 0}
    return {"error": "Book Not Found"}

@app.get("/fine")
def calc_fine(days_late: int, book_type: str = "normal"):
    rates = {"normal": 5, "reference": 10, "rare": 20}
    rate = rates.get(book_type, 5)
    fine = days_late * rate
    return {"fine": fine, "rate": rate}