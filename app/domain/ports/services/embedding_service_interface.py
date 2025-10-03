from abc import ABC, abstractmethod


class IEmbeddingService(ABC):
    @abstractmethod
    async def generate_embedding(self, query: str) -> list[float]:
        """Generate embedding vector from user query using Azure OpenAI"""
        pass
