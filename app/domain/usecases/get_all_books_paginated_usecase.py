from dataclasses import dataclass

from fastapi import Query

from app.domain.entities.book_interface import IBook, IBookSummary
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetAllBooksPaginatedResponse:
    """Response type for a list of books"""
    books: list[IBookSummary]
    total_count: int
    success: bool
    message: str

@dataclass
class GetAllBooksPaginatedRequest:
    """Request type for full list of books"""
    def __init__(
            self,
            limit: int = Query(default=10, ge=1, description="Maximum number of results"),
            offset: int = Query(default=0, ge=0, description="The offset to start with"),
    ):
        self.limit = limit
        self.offset = offset

class OffsetOffLimit(Exception):
    """Raised when offset is unreachable"""
    pass

class NegativeLimit(Exception):
    """Raised when limit is under 1"""
    pass


class GetAllBooksPaginatedUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetAllBooksPaginatedRequest) -> GetAllBooksPaginatedResponse:

        self._validate_request(request)

        try:
            books = await self._book_repository.get_all_paginated(request.limit, request.offset)

            return GetAllBooksPaginatedResponse(
                books=books,
                total_count=len(books),
                success=True,
                message=f"Found {len(books)} books"
            )

        except Exception as e:
            return GetAllBooksPaginatedResponse(
                books=[],
                total_count=0,
                success=False,
                message=f"Failed to list books: {str(e)}"
            )

    def _validate_request(self, request: GetAllBooksPaginatedRequest) -> None:
        """Validates the request"""
        errors: list[Exception] = []

        if request.limit < 1:
            errors.append(NegativeLimit("Limit must be greater than 0"))

        if request.offset < 0:
            errors.append(OffsetOffLimit("Offset must be equal to or greater than 0"))

        if errors:
            raise ValueError(f"validation errors: {', '.join(str(e) for e in errors)}")