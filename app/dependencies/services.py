from app.domain.ports.services.embedding_service_interface import IEmbeddingService
from app.domain.ports.services.llm_agent_service_interface import ILLMAgentService
from app.services.embedding_service import EmbeddingService
from app.services.llm_agent_service import LLMAgentService


def get_embedding_service() -> IEmbeddingService:
    return EmbeddingService()


def get_llm_agent_service() -> ILLMAgentService:
    return LLMAgentService()
