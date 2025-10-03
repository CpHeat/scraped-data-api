from dataclasses import dataclass

from app.domain.entities.genre_interface import IGenre
from app.domain.ports.repositories.genre_repository_interface import IGenreRepository


@dataclass
class GetAllGenresResponse:
    """Response type for full list of genres"""
    genres: list[IGenre]
    total_count: int
    success: bool
    message: str

class GetAllGenresUsecase:
    def __init__(self, genre_repository: IGenreRepository):
        self._genre_repository = genre_repository

    async def execute(self) -> GetAllGenresResponse:

        try:
            genres = await self._genre_repository.get_all_genres()

            return GetAllGenresResponse(
                genres=genres,
                total_count=len(genres),
                success=True,
                message=f"Found {len(genres)} genres"
            )

        except Exception as e:
            return GetAllGenresResponse(
                genres=[],
                total_count=0,
                success=False,
                message=f"Failed to list genres: {str(e)}"
            )