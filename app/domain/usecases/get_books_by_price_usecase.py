from dataclasses import dataclass

from app.domain.entities.book_interface import IBookSummary
from app.domain.ports.repositories.book_repository_interface import IBookRepository


@dataclass
class GetBooksByPriceResponse:
    """Response type for a list of books"""
    books: list[IBookSummary]
    total_count: int
    success: bool
    message: str

@dataclass
class GetBooksByPriceRequest:
    """Request type for list of books by availability status"""
    def __init__(self, price_min: float, price_max: float) -> None:
        self.price_min = price_min
        self.price_max = price_max

@dataclass
class GetBooksByPriceUsecase:
    """Usecase to get all books with pagination"""

    def __init__(self, book_repository: IBookRepository):
        self._book_repository = book_repository

    async def execute(self, request: GetBooksByPriceRequest) -> GetBooksByPriceResponse:

        self._validate_request(request)

        try:
            books = await self._book_repository.get_by_price(request.price_min, request.price_max)

            return GetBooksByPriceResponse(
                books=books,
                total_count=len(books),
                success=True,
                message=f"Found {len(books)} books"
            )

        except Exception as e:
            return GetBooksByPriceResponse(
                books=[],
                total_count=0,
                success=False,
                message=f"Failed to find books: {str(e)}"
            )

    def _validate_request(self, request: GetBooksByPriceRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.price_min or not request.price_max:
            errors.append("You must specify a price_min and a price_max")
        else:
            if request.price_max < request.price_min:
                errors.append("price_min must be inferior or equal to price_max")
            if request.price_min < 0:
                errors.append("price_min must be superior or equal to 0")

        if errors:
            raise ValueError(f"validation errors: {', '.join(errors)}")