from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import String, Text, DateTime, Integer, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from pgvector.sqlalchemy import Vector

from app.data.connection import Base

if TYPE_CHECKING:
    from app.data.models.genre import GenreModel


class BookModel(Base):
    """SQLAlchemy model for books"""

    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    type: Mapped[str] = mapped_column(String(500), nullable=False)
    thumbnail: Mapped[str] = mapped_column(String(500), nullable=False)
    link: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    genre: Mapped[str] = mapped_column(String(100), ForeignKey("genres.genre"), nullable=True)
    availability: Mapped[bool] = mapped_column(Boolean, nullable=False)
    upc: Mapped[str] = mapped_column(String(100), nullable=False)
    description_embedding = mapped_column(Vector(1536), nullable=True)

    # Relations
    genre_rel: Mapped["GenreModel"] = relationship("GenreModel", back_populates="books")
    updates: Mapped[list["BookUpdatesModel"]] = relationship(
        "BookUpdatesModel",
        back_populates="book",
        order_by="desc(BookUpdatesModel.scraped_at)"
    )


class BookUpdatesModel(Base):
    __tablename__ = "updates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    book_id: Mapped[int] = mapped_column(Integer, ForeignKey("books.id"), nullable=False)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    stock: Mapped[int] = mapped_column(Integer, nullable=False)
    tax: Mapped[int] = mapped_column(Integer, nullable=False)
    reviews: Mapped[int] = mapped_column(Integer, nullable=False)
    scraped_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.now(timezone.utc),
        nullable=False,
        index=True
    )

    # Relation
    book: Mapped["BookModel"] = relationship("BookModel", back_populates="updates")