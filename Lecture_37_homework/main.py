from sqlalchemy import create_engine, String, Integer, Boolean, select, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column

sqlalchemy_url = "postgresql+psycopg2://postgres:199406@localhost/PP-42"
engine = create_engine(sqlalchemy_url)
Base = declarative_base()
Session = sessionmaker(bind=engine)

class Book(Base):
    __tablename__ = 'books'
    id = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(200), nullable=False)
    published_year: Mapped[int] = mapped_column(Integer)
    is_available = mapped_column(Boolean, default=True)
    page_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    isbn: Mapped[str | None] = mapped_column(String(20), unique=True, nullable=True)
    borrowed_by_id = mapped_column(ForeignKey('readers.id'), nullable=True)

class Reader(Base):
    __tablename__ = 'readers'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    full_name: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)


