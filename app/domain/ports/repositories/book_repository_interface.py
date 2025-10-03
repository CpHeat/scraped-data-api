from abc import ABC, abstractmethod

from app.domain.entities.book_interface import IBook, IBookSummary, IBookRecommendation, IBookUpdateSummary, IBookUpdate


class IBookRepository(ABC):
    @abstractmethod
    async def get_details(self, id: int) -> IBook:
        pass

    @abstractmethod
    async def get_by_title(self, title: str) -> list[IBookSummary]:
        pass

    @abstractmethod
    async def get_by_rating(self, rating_min: int, rating_max: int) -> list[IBookSummary]:
        pass

    @abstractmethod
    async def get_by_availability(self, available: bool) -> list[IBookSummary]:
        pass

    @abstractmethod
    async def get_all_paginated(self, limit: int=10, offset: int=0) -> list[IBookSummary]:
        pass

    @abstractmethod
    async def get_by_genre(self, genre: str) -> list[IBookSummary]:
        pass

    @abstractmethod
    async def get_by_price(self, price_min: float, price_max: float) -> list[IBookSummary]:
        pass

    @abstractmethod
    async def search_by_similarity(self, query_embedding: list[float], limit: int = 10) -> list[IBookRecommendation]:
        pass

    @abstractmethod
    async def get_evolution(self, id: int, limit: int = 10) -> (IBookUpdateSummary, list[IBookUpdate]):
        pass