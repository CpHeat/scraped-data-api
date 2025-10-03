from dataclasses import dataclass

from app.domain.entities.book_interface import IBook
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBookDetailsResponse:
    """Response type for a list of books"""
    book: IBook|None
    success: bool
    message: str

@dataclass
class GetBookDetailsRequest:
    """Request type for list of books by availability status"""
    def __init__(self, id: int):
        self.id = id

@dataclass
class GetBookDetailsUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBookDetailsRequest) -> GetBookDetailsResponse:

        self._validate_request(request)

        try:
            book = await self._book_repository.get_details(request.id)

            if not book:
                return GetBookDetailsResponse(
                    book=None,
                    success=True,
                    message=f"No book found for id {request.id}"
                )

            return GetBookDetailsResponse(
                book=book,
                success=True,
                message=f"Found {book.title}"
            )

        except Exception as e:
            return GetBookDetailsResponse(
                book=None,
                success=False,
                message=f"Failed to find book: {str(e)}"
            )

    def _validate_request(self, request: GetBookDetailsRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.id:
            errors.append("You must specify an id to search for")
        elif not isinstance(request.id, int):
            errors.append("ID must be an integer")

        if errors:
            raise ValueError(f"Validation errors: {', '.join(errors)}")