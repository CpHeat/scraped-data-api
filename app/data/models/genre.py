from typing import TYPE_CHECKING, List

from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship, foreign

from app.data.connection import Base

if TYPE_CHECKING:
    from app.data.models.book import BookModel


class GenreModel(Base):
    """SQLAlchemy model for genres"""

    __tablename__ = 'genres'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    genre: Mapped[str] = mapped_column(String(100), nullable=False)

    # Relations
    books: Mapped[List["BookModel"]] = relationship("BookModel", back_populates="genre_rel")