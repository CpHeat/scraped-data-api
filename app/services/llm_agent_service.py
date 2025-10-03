import json
from typing import List
from openai import AsyncAzureOpenAI
from app.config import settings
from app.domain.entities.book_interface import IBookRecommendation
from app.domain.ports.services.llm_agent_service_interface import ILLMAgentService


class LLMAgentService(ILLMAgentService):
    def __init__(self):
        self.client = AsyncAzureOpenAI(
            api_key=settings.azure_openai_api_key,
            api_version=settings.azure_openai_chat_api_version,
            azure_endpoint=settings.azure_openai_endpoint
        )
        self.deployment = settings.azure_openai_chat_deployment

    async def recommend_books(self, user_query: str, candidate_books: List[IBookRecommendation], max_recommendations: int = 5) -> List[dict]:
        """
        Use LLM to analyze candidate books and recommend the best matches based on user query
        """
        # Prepare books context for LLM
        books_context = []
        for idx, book in enumerate(candidate_books, 1):
            books_context.append({
                "id": book.id,
                "title": book.title,
                "description": book.description,
                "genre": book.genre,
                "rating": book.rating,
                "price": book.price
            })

        # Create the prompt
        system_prompt = """You are an intelligent book recommendation agent.
Your role is to analyze a list of candidate books and recommand the best ones according to the user's request.

FOr each recommendation item you must provide the following informations:
1. The book ID
2. A clear and concise reason explaining why this book would be a good match for the request

ONLY respond with a valid JSON using this EXACT format:
{
  "recommendations": [
    {
      "book_id": 123,
      "reason": "Clear, concise and pertinent explanation"
    }
  ]
}

Do NOT provide ANY text outside of the JSON."""

        user_prompt = f"""User's request: "{user_query}"

Candidate books (found through similarity search) :
{json.dumps(books_context, ensure_ascii=False, indent=2)}

Recommend the {max_recommendations} best books that match the user's request the best.
Answer ONLY with the JSON, no added text."""

        # Call Azure OpenAI
        response = await self.client.chat.completions.create(
            model=self.deployment,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )

        print("RESPONSE:", response)

        # Parse response
        llm_response = json.loads(response.choices[0].message.content)

        # Match recommendations with full book objects
        recommendations = []
        book_dict = {book.id: book for book in candidate_books}

        for rec in llm_response.get("recommendations", []):
            book_id = rec.get("book_id")
            if book_id in book_dict:
                recommendations.append({
                    "book": book_dict[book_id],
                    "reason": rec.get("reason", "")
                })

        return recommendations