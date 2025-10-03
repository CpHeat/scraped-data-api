import logging
from openai import AsyncAzureOpenAI
from app.config import settings
from app.domain.ports.services.embedding_service_interface import IEmbeddingService

logger = logging.getLogger(__name__)


class EmbeddingService(IEmbeddingService):
    def __init__(self) -> None:
        self.client = AsyncAzureOpenAI(
            api_key=settings.azure_openai_api_key,
            api_version=settings.azure_openai_embedding_api_version,
            azure_endpoint=settings.azure_openai_endpoint
        )
        self.deployment = settings.azure_openai_embedding_deployment
        logger.info(f"EmbeddingService initialized")

    async def generate_embedding(self, query: str) -> list[float]:
        """Generate embedding vector from user query using Azure OpenAI"""
        try:
            logger.info(f"Generating embedding for user query")
            response = await self.client.embeddings.create(
                input=query,
                model=self.deployment
            )
            logger.info(f"Embedding generated successfully")
            return response.data[0].embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {str(e)}")
            raise
