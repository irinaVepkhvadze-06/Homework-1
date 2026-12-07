import psycopg2
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import select
from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column

def create_connection():
    return psycopg2.connect(
        host="localhost",
        port="5432",
        dbname="PP-42",
        user="postgres",
        password="199406"
)

conn = create_connection()
print("connection established successfully.")


password = "199406"

engine = create_engine(f'postgresql+psycopg2://postgres:{password}@localhost/PP-42')

Base = declarative_base()
Session = sessionmaker(bind=engine)

class Book(Base):
    __tablename__ = 'books'

    id = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(200), nullable=False)
    published_year: Mapped[int] = mapped_column(Integer)
    is_available = mapped_column(Boolean, default=True)


Base.metadata.create_all(engine)

with Session() as session:
    book_1 = Book(
        title="The Great Gatsby", 
        author="F. Scott Fitzgerald", 
        published_year=1925)

    book_2 = Book(
        title="To Kill a Mockingbird", 
        author="Harper Lee", 
        published_year=1960)
    book_3 = Book(
        title="1984", 
        author="George Orwell", 
        published_year=1949)
    book_4 = Book(
        title="Pride and Prejudice", 
        author="Jane Austen", 
        published_year=1813)
    book_5 = Book(
        title="The Catcher in the Rye", 
        author="J.D. Salinger", 
        published_year=1951)
    session.add_all([book_1, book_2, book_3, book_4, book_5])
    session.commit()
    print("New book added successfully.")


    stmt = select(Book)
    books = session.scalars(stmt).all()

    for book in books:
        print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Published Year: {book.published_year}, Available: {book.is_available}")


def get_available_books():
    with Session() as session:
        stmt = select(Book).where(Book.is_available == True)
        available_books = session.scalars(stmt).all()
        return available_books

books = get_available_books()
for book in books:
    print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Published Year: {book.published_year}, Available: {book.is_available}")


def get_books_by_author(author_name):
    with Session() as session:
        stmt = select(Book).where(Book.author == author_name)
        books_by_author = session.scalars(stmt).all()
        return books_by_author

orwell_books = get_books_by_author("George Orwell")
for book in orwell_books:
    print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Published Year: {book.published_year}, Available: {book.is_available}")


def borrow_book(book_id):
    with Session() as session:
        book = session.get(Book, book_id)
        if book is None:
            print("Book not found.")
            return
        if book.is_available:
            book.is_available = False
            session.commit()
            print(f"Book '{book.title}' has been borrowed.")
        else:
            print("Book is not available for borrowing.")

borrow_book(1)

def delete_book(book_id):
    with Session() as session:
        book = session.get(Book, book_id)
        if book is None:
            print("Book not found.")
            return
        session.delete(book)
        session.commit()
        print(f"Book '{book.title}' has been deleted.")

delete_book(3)

def get_all_books():
    with Session() as session:
        stmt = select(Book).order_by(Book.id)
        all_books = session.scalars(stmt).all()
        return all_books

books = get_all_books()   
for book in books:
    print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Published Year: {book.published_year}, Available: {book.is_available}")

