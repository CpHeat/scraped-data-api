from dataclasses import dataclass
from typing import List

from app.domain.entities.book_interface import IBook, IBookRecommendation
from app.domain.ports.repositories.book_repository_interface import IBookRepository
from app.domain.ports.services.embedding_service_interface import IEmbeddingService
from app.domain.ports.services.llm_agent_service_interface import ILLMAgentService


@dataclass
class BookRecommendation:
    """A single book recommendation with reason"""
    book: IBookRecommendation
    reason: str


@dataclass
class GetAIBookRecommendationResponse:
    """Response type for AI book recommendations"""
    recommendations: List[BookRecommendation]
    total_count: int
    success: bool
    message: str


@dataclass
class GetAIBookRecommendationRequest:
    """Request type for AI book recommendations"""
    def __init__(self, query: str, max_results: int = 5):
        self.query = query
        self.max_results = max_results


class GetAIBookRecommendationUsecase:
    """Usecase to get AI-powered book recommendations"""

    def __init__(
        self,
        book_repository: IBookRepository,
        embedding_service: IEmbeddingService,
        llm_agent_service: ILLMAgentService
    ):
        self._book_repository = book_repository
        self._embedding_service = embedding_service
        self._llm_agent_service = llm_agent_service

    async def execute(self, request: GetAIBookRecommendationRequest) -> GetAIBookRecommendationResponse:
        """Execute AI book recommendation"""
        self._validate_request(request)

        try:
            # Generate embedding from user query
            query_embedding = await self._embedding_service.generate_embedding(request.query)

            # Search for similar books (retrieve more candidates than needed)
            candidate_limit = request.max_results * 3  # Get 3x candidates for LLM to analyze
            candidate_books = await self._book_repository.search_by_similarity(
                query_embedding=query_embedding,
                limit=candidate_limit
            )

            if not candidate_books:
                return GetAIBookRecommendationResponse(
                    recommendations=[],
                    total_count=0,
                    success=True,
                    message="No books found matching your query"
                )

            # Use LLM agent to recommend the best matches
            llm_recommendations = await self._llm_agent_service.recommend_books(
                user_query=request.query,
                candidate_books=candidate_books,
                max_recommendations=request.max_results
            )

            # Convert to response format
            recommendations = [
                BookRecommendation(
                    book=rec["book"],
                    reason=rec["reason"]
                )
                for rec in llm_recommendations
            ]

            return GetAIBookRecommendationResponse(
                recommendations=recommendations,
                total_count=len(recommendations),
                success=True,
                message=f"Found {len(recommendations)} recommendations"
            )

        except Exception as e:
            return GetAIBookRecommendationResponse(
                recommendations=[],
                total_count=0,
                success=False,
                message=f"Failed to get recommendations: {str(e)}"
            )

    def _validate_request(self, request: GetAIBookRecommendationRequest) -> None:
        """Validates the request"""
        errors = []

        if not request.query or not request.query.strip():
            errors.append("Query cannot be empty")

        if request.max_results < 1:
            errors.append("max_results must be at least 1")

        if request.max_results > 20:
            errors.append("max_results cannot exceed 20")

        if errors:
            raise ValueError(f"Validation errors: {', '.join(errors)}")
