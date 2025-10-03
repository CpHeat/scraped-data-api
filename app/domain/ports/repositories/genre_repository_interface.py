from abc import ABC, abstractmethod

from app.domain.entities.genre_interface import IGenre


class IGenreRepository(ABC):
    @abstractmethod
    async def get_all_genres(self) -> list[IGenre]:
        pass