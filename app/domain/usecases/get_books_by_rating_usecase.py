from dataclasses import dataclass

from app.domain.entities.book_interface import IBookSummary
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBooksByRatingResponse:
    """Response type for a list of books"""
    books: list[IBookSummary]
    total_count: int
    success: bool
    message: str

@dataclass
class GetBooksByRatingRequest:
    """Request type for list of books by availability status"""
    def __init__(self, rating_min: int, rating_max: int) -> None:
        self.rating_min = rating_min
        self.rating_max = rating_max

@dataclass
class GetBooksByRatingUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBooksByRatingRequest) -> GetBooksByRatingResponse:

        self._validate_request(request)

        try:
            books = await self._book_repository.get_by_rating(request.rating_min, request.rating_max)

            return GetBooksByRatingResponse(
                books=books,
                total_count=len(books),
                success=True,
                message=f"Found {len(books)} books"
            )

        except Exception as e:
            return GetBooksByRatingResponse(
                books=[],
                total_count=0,
                success=False,
                message=f"Failed to find books: {str(e)}"
            )

    def _validate_request(self, request: GetBooksByRatingRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.rating_min or not request.rating_max:
            errors.append("You must specify a rating_min and a rating_max")
        else:
            if request.rating_max < request.rating_min:
                errors.append("rating_min must be inferior or equal to rating_max")
            if request.rating_min < 0:
                errors.append("rating_min must be superior or equal to 0")

        if errors:
            raise ValueError(f"validation errors: {', '.join(errors)}")