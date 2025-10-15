"""Configuration settings for the AI agent application."""

import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuration settings for the application."""

    AZURE_OPENAI_API_KEY: str
    AZURE_OPENAI_ENDPOINT: str
    AZURE_OPENAI_API_VERSION: str
    AZURE_OPENAI_DEPLOYMENT: str
    AZURE_OPENAI_EMBEDDINGS: str
    POSTGRES_HOST: str
    POSTGRES_PORT: str
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    DEBUG: bool

    PROJECT_NAME: str = "AI Agent App"
    API_V1_STR: str = "/api/v1"
    BACKEND_MODEL_NAME: str = "gpt-4o"
    SCREENSHOT_DIRECTORY: str = "screenshots"

    model_config = {"env_file": ".env"}


load_dotenv()

settings = Settings(
    AZURE_OPENAI_API_KEY=os.getenv("AZURE_OPENAI_API_KEY", ""),
    AZURE_OPENAI_ENDPOINT=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
    AZURE_OPENAI_API_VERSION=os.getenv(
        "AZURE_OPENAI_API_VERSION", "2025-03-01-preview"
    ),
    AZURE_OPENAI_DEPLOYMENT=os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
    AZURE_OPENAI_EMBEDDINGS=os.getenv(
        "AZURE_OPENAI_EMBEDDINGS", "text-embedding-3-small"
    ),
    POSTGRES_HOST=os.getenv("POSTGRES_HOST", "localhost"),
    POSTGRES_PORT=os.getenv("POSTGRES_PORT", "5432"),
    POSTGRES_DB=os.getenv("POSTGRES_DB", "beetroot_ai"),
    POSTGRES_USER=os.getenv("POSTGRES_USER", "beetroot_ai"),
    POSTGRES_PASSWORD=os.getenv("POSTGRES_PASSWORD", "beetroot_ai"),
    DEBUG=os.getenv("DEBUG", "False").lower() in ("true", "1", "yes", "y"),
)
