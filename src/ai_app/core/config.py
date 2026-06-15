from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
import os

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    APP_ENV: str = "development"
    LOG_LEVEL: str = "info"
    DATABASE_URL: str = "sqlite:///./app.db"

    LLM_PROVIDER: str = "echo"  # echo|openai
    EMBEDDINGS_PROVIDER: str = "local"  # local|openai

    OPENAI_API_KEY: str | None = None
    OPENAI_CHAT_MODEL: str = "gpt-4o-mini"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"

settings = Settings()
