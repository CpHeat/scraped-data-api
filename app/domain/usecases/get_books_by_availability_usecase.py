from dataclasses import dataclass

from app.domain.entities.book_interface import IBookSummary
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBooksByAvailabilityResponse:
    """Response type for a list of books"""
    books: list[IBookSummary]
    total_count: int
    success: bool
    message: str

@dataclass
class GetBooksByAvailabilityRequest:
    """Request type for list of books by availability status"""
    def __init__(self, available: bool):
        self.available = available

@dataclass
class GetBooksByAvailabilityUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBooksByAvailabilityRequest) -> GetBooksByAvailabilityResponse:

        self._validate_request(request)

        try:
            books = await self._book_repository.get_by_availability(request.available)

            return GetBooksByAvailabilityResponse(
                books=books,
                total_count=len(books),
                success=True,
                message=f"Found {len(books)} books"
            )

        except Exception as e:
            return GetBooksByAvailabilityResponse(
                books=[],
                total_count=0,
                success=False,
                message=f"Failed to find books: {str(e)}"
            )

    def _validate_request(self, request: GetBooksByAvailabilityRequest) -> None:
        """Validates the request"""
        errors = []

        if not isinstance(request.available, bool):
            errors.append("You must specify an availability (true/false)")

        if errors:
            raise ValueError(f"Validation errors: {', '.join(errors)}")