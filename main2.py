
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="College Library Management API")


# Pydantic Model
class Book(BaseModel):
    title: str = Field(min_length=2)
    author: str
    price: float = Field(gt=0)
    category: str


# Temporary Database
books = [
    {
        "id": 1,
        "title": "Python Prog.",
        "author": "Guido",
        "price": 500,
        "category": "Programming"
    },
    {
        "id": 2,
        "title": "JAVA Prog.",
        "author": "James",
        "price": 700,
        "category": "Programming"
    }
]


# Home API
@app.get("/")
def home():
    return {"message": "Welcome to College Library"}


# Get All Books
@app.get("/books")
def get_books():
    return books


# Get Book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# Search Book by ID
@app.get("/search/id/{book_id}")
def search_book_by_id(book_id: int):
    result = [
        book for book in books
        if book["id"] == book_id
    ]

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return result


# Add Book
@app.post("/books", status_code=201)
def add_book(book: Book):
    new_id = max(
        (b["id"] for b in books),
        default=0
    ) + 1

    new_book = {
        "id": new_id,
        **book.model_dump()
    }

    books.append(new_book)

    return {
        "message": "Book added successfully",
        "data": new_book
    }


# Update Book
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books[index] = {
                "id": book_id,
                **updated_book.model_dump()
            }

            return {
                "message": "Book updated successfully",
                "data": books[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# Delete Book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            deleted = books.pop(index)

            return {
                "message": "Book deleted successfully",
                "data": deleted
            }

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# Search Books by Category
@app.get("/search")
def search_books(category: str):
    result = [
        book for book in books
        if book["category"].lower() == category.lower()
    ]

    return result
