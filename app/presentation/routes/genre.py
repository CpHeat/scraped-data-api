from fastapi import APIRouter, Depends, HTTPException
from starlette import status

from app.dependencies.usecases import get_get_all_genres_usecase
from app.domain.usecases.get_all_genres_usecase import GetAllGenresUsecase
from app.presentation.schemas.error import ErrorResponse
from app.presentation.schemas.genre import GenresListResponse, GenreResponse


router = APIRouter(prefix="/genre", tags=["Genre"])

@router.get(
    "/all",
    response_model=GenresListResponse,
    responses={
            200: {"description": "List of genres"},
            500: {"model": ErrorResponse, "description": "Internal server error"}
        },
        summary="Get all genres",
        description="Get a list of all the book genres"
)
async def get_genres(
    use_case: GetAllGenresUsecase = Depends(get_get_all_genres_usecase)
) -> GenresListResponse:
    """Get all genres"""
    try:
        response = await use_case.execute()

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        genres_response = [
            GenreResponse(
                genre_id=genre.id,
                genre=genre.genre
            )
            for genre in response.genres
        ]

        return GenresListResponse(
            genres=genres_response,
            total_count=response.total_count
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve genres: {str(e)}"
        )