from fastapi import Depends

from app.dependencies.repositories import get_genre_repository, get_book_repository
from app.dependencies.services import get_embedding_service, get_llm_agent_service
from app.domain.ports.repositories.book_repository_interface import IBookRepository
from app.domain.ports.repositories.genre_repository_interface import IGenreRepository
from app.domain.ports.services.embedding_service_interface import IEmbeddingService
from app.domain.ports.services.llm_agent_service_interface import ILLMAgentService
from app.domain.usecases.get_all_books_paginated_usecase import GetAllBooksPaginatedUsecase
from app.domain.usecases.get_all_genres_usecase import GetAllGenresUsecase
from app.domain.usecases.get_book_details import GetBookDetailsUsecase
from app.domain.usecases.get_book_evolution import GetBookEvolutionUsecase
from app.domain.usecases.get_books_by_availability_usecase import GetBooksByAvailabilityUsecase
from app.domain.usecases.get_books_by_genre_usecase import GetBooksByGenreUsecase
from app.domain.usecases.get_books_by_price_usecase import GetBooksByPriceUsecase
from app.domain.usecases.get_books_by_rating_usecase import GetBooksByRatingUsecase
from app.domain.usecases.get_books_by_title_usecase import GetBooksByTitleUsecase
from app.domain.usecases.get_ai_book_recommendation_usecase import GetAIBookRecommendationUsecase


def get_get_all_genres_usecase(
  genre_repository: IGenreRepository = Depends(get_genre_repository)
) -> GetAllGenresUsecase:
  return GetAllGenresUsecase(genre_repository)

def get_get_all_books_paginated_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetAllBooksPaginatedUsecase:
  return GetAllBooksPaginatedUsecase(book_repository)

def get_get_books_by_title_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBooksByTitleUsecase:
  return GetBooksByTitleUsecase(book_repository)

def get_get_books_by_availability_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBooksByAvailabilityUsecase:
  return GetBooksByAvailabilityUsecase(book_repository)

def get_get_books_by_genre_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBooksByGenreUsecase:
  return GetBooksByGenreUsecase(book_repository)

def get_get_books_by_price_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBooksByPriceUsecase:
  return GetBooksByPriceUsecase(book_repository)

def get_get_books_by_rating_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBooksByRatingUsecase:
  return GetBooksByRatingUsecase(book_repository)

def get_get_book_details_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBookDetailsUsecase:
  return GetBookDetailsUsecase(book_repository)

def get_get_book_evolution_usecase(
        book_repository: IBookRepository = Depends(get_book_repository)
) -> GetBookEvolutionUsecase:
  return GetBookEvolutionUsecase(book_repository)

def get_ai_book_recommendation_usecase(
        book_repository: IBookRepository = Depends(get_book_repository),
        embedding_service: IEmbeddingService = Depends(get_embedding_service),
        llm_agent_service: ILLMAgentService = Depends(get_llm_agent_service)
) -> GetAIBookRecommendationUsecase:
  return GetAIBookRecommendationUsecase(book_repository, embedding_service, llm_agent_service)