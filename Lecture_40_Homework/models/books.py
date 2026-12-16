from sqlalchemy import Boolean, Integer, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from database import SessionLocal, engine



class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    pages: Mapped[int] = mapped_column(Integer, nullable=False)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

Base.metadata.create_all(bind=engine)

with SessionLocal() as db:
    existing_books = db.scalars(select(Book)).all()
    if not existing_books:
        book1 = Book(title="The Great Gatsby", author="F. Scott Fitzgerald", pages=180, is_available=True)
        book2 = Book(title="To Kill a Mockingbird", author="Harper Lee", pages=281, is_available=True)
        book3 = Book(title="1984", author="George Orwell", pages=328, is_available=False)
        book4 = Book(title="Pride and Prejudice", author="Jane Austen", pages=279, is_available=True)

        db.add_all([book1, book2, book3, book4])
        db.commit()

