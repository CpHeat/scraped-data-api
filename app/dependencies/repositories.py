from fastapi import Depends

from app.data.repositories.book_repository import BookRepository
from app.data.repositories.genre_repository import GenreRepository
from app.dependencies.database import get_db_session
from app.domain.ports.repositories.book_repository_interface import IBookRepository
from app.domain.ports.repositories.genre_repository_interface import IGenreRepository

from sqlalchemy.ext.asyncio import AsyncSession


def get_genre_repository(
        session: AsyncSession = Depends(get_db_session)
) -> IGenreRepository:
    return GenreRepository(session)

def get_book_repository(
        session: AsyncSession = Depends(get_db_session)
) -> IBookRepository:
    return BookRepository(session)