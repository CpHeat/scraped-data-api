from dataclasses import dataclass

from fastapi import Query

from app.domain.entities.book_interface import IBookSummary
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBooksByTitleResponse:
    """Response type for a list of books"""
    books: list[IBookSummary]
    total_count: int
    success: bool
    message: str

@dataclass
class GetBooksByTitleRequest:
    """Request type for full list of books"""
    def __init__(
            self,
            title: str = Query(description="The title to search for")
    ):
        self.title = title

@dataclass
class GetBooksByTitleUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBooksByTitleRequest) -> GetBooksByTitleResponse:

        self._validate_request(request)

        try:
            books = await self._book_repository.get_by_title(request.title)

            return GetBooksByTitleResponse(
                books=books,
                total_count=len(books),
                success=True,
                message=f"Found {len(books)} books"
            )

        except Exception as e:
            return GetBooksByTitleResponse(
                books=[],
                total_count=0,
                success=False,
                message=f"Failed to find books: {str(e)}"
            )

    def _validate_request(self, request: GetBooksByTitleRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.title:
            errors.append("You must specify a title to search for")

        if errors:
            raise ValueError(f"Validation errors: {', '.join(errors)}")