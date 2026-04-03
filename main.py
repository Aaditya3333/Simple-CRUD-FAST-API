from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Book(BaseModel):
    title: str
    author: str
    pages: int

books=[]

#Create
@app.post("/books")
def create_book(book: Book):
    books.append(book)
    return {"message": "Book created successfully", "book": book}

#Read
@app.get("/books")
def get_books():
    return books

#Update
@app.put("/books/{book_id}")
def update_book(book_id:int,updated_book:Book):
    if book_id <0 or book_id >= len(books):
        raise HTTPException(status_code=404, detail= "Book not found")
    books[book_id] = updated_book
    return {"message":"Book updated", "book":updated_book}

#DELETE
@app.delete("/books/{book_id}")
def delete_book(book_id:int):
    if book_id < 0 or book_id >= len(books):
        raise HTTPException (status_code=404, detail= "Book not found")
    deleted_book = books.pop(book_id)
    return {"message": "Book Deleted", "book":deleted_book}