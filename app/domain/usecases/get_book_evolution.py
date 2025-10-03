from dataclasses import dataclass

from app.domain.entities.book_interface import IBook, IBookUpdateSummary, IBookUpdate
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBookEvolutionResponse:
    """Response type for a book updates"""
    book: IBookUpdateSummary
    updates: list[IBookUpdate]
    success: bool
    message: str

@dataclass
class GetBookEvolutionRequest:
    """Request type for a book updates"""
    def __init__(self, id: int, limit: int = 10) -> None:
        self.id = id
        self.limit = limit

@dataclass
class GetBookEvolutionUsecase:
    """Usecase to get the updates for a book"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBookEvolutionRequest) -> GetBookEvolutionResponse:

        self._validate_request(request)

        try:
            book, updates = await self._book_repository.get_evolution(request.id, request.limit)

            if not book:
                return GetBookEvolutionResponse(
                    book=None,
                    updates=[],
                    success=True,
                    message=f"No book found for id {request.id}"
                )

            return GetBookEvolutionResponse(
                book=book,
                updates=updates,
                success=True,
                message=f"Found {book.title}"
            )

        except Exception as e:
            return GetBookEvolutionResponse(
                book=None,
                updates=[],
                success=False,
                message=f"Failed to find book: {str(e)}"
            )

    def _validate_request(self, request: GetBookEvolutionRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.id:
            errors.append("You must specify an id to search for")
        elif not isinstance(request.id, int):
            errors.append("ID must be an integer")

        if errors:
            raise ValueError(f"Validation errors: {', '.join(errors)}")