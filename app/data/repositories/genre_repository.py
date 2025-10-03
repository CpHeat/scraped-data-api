from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.data.models.genre import GenreModel
from app.domain.entities.genre_interface import IGenre
from app.domain.ports.repositories.genre_repository_interface import IGenreRepository


class GenreRepository(IGenreRepository):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_all_genres(self) -> List[IGenre]:
        stmt = select(GenreModel).order_by(GenreModel.genre)
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._model_to_entity(model) for model in models] if models else []

    def _model_to_entity(self, model: GenreModel) -> IGenre:
        return IGenre(
            id=model.id,
            genre=model.genre,
        )