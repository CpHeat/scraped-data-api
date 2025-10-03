from abc import ABC, abstractmethod
from typing import List
from app.domain.entities.book_interface import IBookRecommendation


class ILLMAgentService(ABC):
    @abstractmethod
    async def recommend_books(self, user_query: str, candidate_books: List[IBookRecommendation], max_recommendations: int = 5) -> List[dict]:
        """
        Use LLM to analyze candidate books and recommend the best matches based on user query

        Args:
            user_query: The user's request/question
            candidate_books: List of similar books found by vector search
            max_recommendations: Maximum number of books to recommend

        Returns:
            List of dicts with 'book' (IBookRecommendation) and 'reason' (str) keys
        """
        pass
