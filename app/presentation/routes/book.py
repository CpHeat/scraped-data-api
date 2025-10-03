from fastapi import APIRouter, Depends, HTTPException, Query
from starlette import status

from app.dependencies.usecases import get_get_all_books_paginated_usecase, get_get_books_by_title_usecase, \
    get_get_books_by_availability_usecase, get_get_books_by_genre_usecase, get_get_books_by_price_usecase, \
    get_get_books_by_rating_usecase, get_get_book_details_usecase, get_ai_book_recommendation_usecase, \
    get_get_book_evolution_usecase
from app.domain.usecases.get_all_books_paginated_usecase import GetAllBooksPaginatedUsecase, GetAllBooksPaginatedRequest
from app.domain.usecases.get_book_details import GetBookDetailsRequest, GetBookDetailsUsecase
from app.domain.usecases.get_book_evolution import GetBookEvolutionRequest, GetBookEvolutionUsecase
from app.domain.usecases.get_books_by_availability_usecase import GetBooksByAvailabilityRequest, \
    GetBooksByAvailabilityUsecase
from app.domain.usecases.get_books_by_genre_usecase import GetBooksByGenreRequest, GetBooksByGenreUsecase
from app.domain.usecases.get_books_by_price_usecase import GetBooksByPriceRequest, GetBooksByPriceUsecase
from app.domain.usecases.get_books_by_rating_usecase import GetBooksByRatingUsecase, GetBooksByRatingRequest
from app.domain.usecases.get_books_by_title_usecase import GetBooksByTitleUsecase, GetBooksByTitleRequest
from app.domain.usecases.get_ai_book_recommendation_usecase import GetAIBookRecommendationUsecase, GetAIBookRecommendationRequest
from app.presentation.schemas.book import (BooksListResponse, BookSummaryResponse, BookDetailsResponse, BookResponse)
from app.presentation.schemas.book_recommendations import BookRecommendationsResponse, BookRecommendationRequest, \
    BookRecommendationsResponse, BookRecommendationResponse, BookRecommendationSummaryResponse
from app.presentation.schemas.book_updates import BookEvolutionResponse, BookUpdateSummaryResponse, BookUpdateResponse
from app.presentation.schemas.error import ErrorResponse


router = APIRouter(prefix="/book", tags=["Book"])

@router.get(
    "/all",
    response_model=BooksListResponse,
    responses={
        200: {"description": "List of books"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Get all books (paginated)",
    description="Get a list of all the books (paginated)"
)
async def get_all_books_paginated(
    request: GetAllBooksPaginatedRequest = Depends(),
    use_case: GetAllBooksPaginatedUsecase = Depends(get_get_all_books_paginated_usecase)
) -> BooksListResponse:
    """Get all books (paginated)"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        books_response = [
            BookSummaryResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                link=book.link,
                genre=book.genre,
                price=book.price,
                rating=book.rating
            )
            for book in response.books
        ]

        return BooksListResponse(
            books=books_response,
            total_count=response.total_count
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )

@router.get(
    "/get_by_title",
    response_model=BooksListResponse,
    responses={
        200: {"description": "List of books"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Search for books by their title",
    description="Get a list of books from a title search"
)
async def get_books_by_title(
        request: GetBooksByTitleRequest = Depends(),
        use_case: GetBooksByTitleUsecase = Depends(get_get_books_by_title_usecase)
) -> BooksListResponse:
    """Get a list of books from a title search"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        books_response = [
            BookSummaryResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                link=book.link,
                genre=book.genre,
                price=book.price,
                rating=book.rating
            )
            for book in response.books
        ]

        return BooksListResponse(
            books=books_response,
            total_count=response.total_count
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )

@router.get(
    "/get_by_availability",
    response_model=BooksListResponse,
    responses={
        200: {"description": "List of books"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Search for books by their title",
    description="Get a list of books from a title search"
)
async def get_books_by_availability(
        request: GetBooksByAvailabilityRequest = Depends(),
        use_case: GetBooksByAvailabilityUsecase = Depends(get_get_books_by_availability_usecase)
) -> BooksListResponse:
    """Get a list of books from a title search"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        books_response = [
            BookSummaryResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                link=book.link,
                genre=book.genre,
                price=book.price,
                rating=book.rating
            )
            for book in response.books
        ]

        return BooksListResponse(
            books=books_response,
            total_count=response.total_count
        )


    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )

@router.get(
    "/get_by_genre",
    response_model=BooksListResponse,
    responses={
        200: {"description": "List of books"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Search for books by their genre",
    description="Get a list of books from a genre search"
)
async def get_books_by_genre(
        request: GetBooksByGenreRequest = Depends(),
        use_case: GetBooksByGenreUsecase = Depends(get_get_books_by_genre_usecase)
) -> BooksListResponse:
    """Get a list of books from a genre search"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        books_response = [
            BookSummaryResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                link=book.link,
                genre=book.genre,
                price=book.price,
                rating=book.rating
            )
            for book in response.books
        ]

        return BooksListResponse(
            books=books_response,
            total_count=response.total_count
        )


    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )

@router.get(
    "/get_by_price",
    response_model=BooksListResponse,
    responses={
        200: {"description": "List of books"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Search for books by their price",
    description="Get a list of books from a price search"
)
async def get_books_by_price(
        request: GetBooksByPriceRequest = Depends(),
        use_case: GetBooksByPriceUsecase = Depends(get_get_books_by_price_usecase)
) -> BooksListResponse:
    """Get a list of books from a price search"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        books_response = [
            BookSummaryResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                link=book.link,
                genre=book.genre,
                price=book.price,
                rating=book.rating
            )
            for book in response.books
        ]

        return BooksListResponse(
            books=books_response,
            total_count=response.total_count
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )

@router.get(
    "/get_by_rating",
    response_model=BooksListResponse,
    responses={
        200: {"description": "List of books"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Search for books by their rating",
    description="Get a list of books from a rating search"
)
async def get_books_by_rating(
        request: GetBooksByRatingRequest = Depends(),
        use_case: GetBooksByRatingUsecase = Depends(get_get_books_by_rating_usecase)
) -> BooksListResponse:
    """Get a list of books from a price search"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        books_response = [
            BookSummaryResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                link=book.link,
                genre=book.genre,
                price=book.price,
                rating=book.rating
            )
            for book in response.books
        ]

        return BooksListResponse(
            books=books_response,
            total_count=response.total_count
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )

@router.get(
    "/get_details",
    response_model=BookResponse,
    responses={
        200: {"description": "A book details"},
        404: {"model": ErrorResponse, "description": "Book not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Get book details by its ID",
    description="Get full details from a book"
)
async def get_book_details(
        request: GetBookDetailsRequest = Depends(),
        use_case: GetBookDetailsUsecase = Depends(get_get_book_details_usecase)
) -> BookResponse:
    """Get book details from its ID"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        if not response.book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=response.message
            )

        book = response.book

        book_response = BookDetailsResponse(
                id=book.id,
                title=book.title,
                type=book.type,
                thumbnail=book.thumbnail,
                link=book.link,
                description=book.description,
                genre=book.genre,
                rating=book.rating,
                price=book.price,
                availability=book.availability,
                stock=book.stock,
                upc=book.upc,
                tax=book.tax,
                reviews=book.reviews,
                scraped_at=book.scraped_at
            )

        return BookResponse(
            book=book_response
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve books: {str(e)}"
        )


@router.post(
    "/recommend",
    response_model=BookRecommendationsResponse,
    responses={
        200: {"description": "AI-powered book recommendations"},
        400: {"model": ErrorResponse, "description": "Invalid request"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Get AI-powered book recommendations",
    description="Get intelligent book recommendations based on natural language query using AI agent"
)
async def get_ai_book_recommendations(
        request: BookRecommendationRequest,
        use_case: GetAIBookRecommendationUsecase = Depends(get_ai_book_recommendation_usecase)
) -> BookRecommendationsResponse:
    """Get AI-powered book recommendations based on user query"""
    try:
        # Convert API request to use case request
        usecase_request = GetAIBookRecommendationRequest(
            query=request.query,
            max_results=request.max_results
        )

        response = await use_case.execute(usecase_request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        # Convert use case response to API response
        recommendations_response = [
            BookRecommendationResponse(
                book=BookRecommendationSummaryResponse(
                    id=rec.book.id,
                    title=rec.book.title,
                    type=rec.book.type,
                    link=rec.book.link,
                    description=rec.book.description,
                    genre=rec.book.genre,
                    rating=rec.book.rating,
                    price=rec.book.price
                ),
                reason=rec.reason
            )
            for rec in response.recommendations
        ]

        return BookRecommendationsResponse(
            recommendations=recommendations_response,
            total_count=response.total_count
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get recommendations: {str(e)}"
        )

@router.get(
    "/get_evolution",
    response_model=BookEvolutionResponse,
    responses={
        200: {"description": "A book evolution"},
        404: {"model": ErrorResponse, "description": "Book not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    summary="Get book evolution by its ID",
    description="Get full evolution details from a book"
)
async def get_book_evolution(
        request: GetBookEvolutionRequest = Depends(),
        use_case: GetBookEvolutionUsecase = Depends(get_get_book_evolution_usecase)
) -> BookEvolutionResponse:
    """Get book evolution details from its ID"""
    try:
        response = await use_case.execute(request)

        if not response.success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=response.message
            )

        if not response.book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=response.message
            )

        book = response.book
        updates = response.updates

        book_response = BookUpdateSummaryResponse(
            id=book.id,
            title=book.title,
            type=book.type,
            link=book.link,
            genre=book.genre
        )

        updates_response = []
        for update in updates:
            updates_response.append(
                BookUpdateResponse(
                    price=update.price,
                    rating=update.rating,
                    scraped_at=update.scraped_at
                )
            )

        return BookEvolutionResponse(
            book=book_response,
            updates=updates_response
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve book evolution: {str(e)}"
        )