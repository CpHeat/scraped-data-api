from dataclasses import dataclass

from app.domain.entities.book_interface import IBookSummary
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBooksByGenreResponse:
    """Response type for a list of books"""
    books: list[IBookSummary]
    total_count: int
    success: bool
    message: str

@dataclass
class GetBooksByGenreRequest:
    """Request type for list of books by availability status"""
    def __init__(self, genre: str):
        self.genre = genre

@dataclass
class GetBooksByGenreUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBooksByGenreRequest) -> GetBooksByGenreResponse:

        self._validate_request(request)

        try:
            books = await self._book_repository.get_by_genre(request.genre)

            return GetBooksByGenreResponse(
                books=books,
                total_count=len(books),
                success=True,
                message=f"Found {len(books)} books"
            )

        except Exception as e:
            return GetBooksByGenreResponse(
                books=[],
                total_count=0,
                success=False,
                message=f"Failed to find books: {str(e)}"
            )

    def _validate_request(self, request: GetBooksByGenreRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.genre:
            errors.append("You must specify a genre to search for")

        if errors:
            raise ValueError(f"Validation errors: {', '.join(errors)}")