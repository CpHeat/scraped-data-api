from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional, List


class Settings(BaseSettings):
    # API Configuration
    api_title: str = "Data Scraping API"
    api_version: str = "0.9.1"
    debug: bool = True
    sql_debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000

    # Database Configuration (Azure PostgreSQL)
    db_host: Optional[str] = None
    db_port: int = 5432
    db_name: Optional[str] = None
    db_username: Optional[str] = None
    db_password: Optional[str] = None
    db_ssl_mode: str = "require"

    # Azure OpenAI Configuration
    azure_openai_api_key: Optional[str] = None
    azure_openai_endpoint: Optional[str] = None
    azure_openai_chat_api_version: Optional[str] = None
    azure_openai_chat_deployment: Optional[str] = None
    azure_openai_embedding_api_version: Optional[str] = None
    azure_openai_embedding_deployment: Optional[str] = None

    model_config = SettingsConfigDict(env_file=".env")

    @property
    def database_url(self) -> Optional[str]:
        """Construct PostgreSQL connection URL for Azure"""
        if not all([self.db_host, self.db_username, self.db_password, self.db_name]):
            return None
        return f"postgresql+asyncpg://{self.db_username}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}?ssl={self.db_ssl_mode}"

# Create global settings instance
settings = Settings()