from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from models import *
from sqlalchemy import select
from schema import BookSchema, BookListSchema
from database import get_db


app = FastAPI(title="My Book Management API", version="1.0.0")

@app.get("/books", response_model=BookListSchema)
def get_books(db: Session = Depends(get_db)):
    stmt = select(Book).order_by(Book.id)
    books = db.scalars(stmt).all()
    return {"books": books}


@app.get("/books/{book_id}", response_model=BookSchema)
def get_book(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalar(stmt)

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book