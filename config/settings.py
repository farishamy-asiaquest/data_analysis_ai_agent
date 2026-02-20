"""Configuration settings for the AI data analysis agent."""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Configuration settings for the application."""
    
    # Database settings
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost:5432/your_database"
    )
    
    # OpenRouter settings
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")
    OPENROUTER_BASE_URL: str = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "openai/gpt-5-nano")
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0"))
    
    # Agent settings
    MAX_RESULTS: int = int(os.getenv("MAX_RESULTS", "100"))
    VERBOSE: bool = os.getenv("VERBOSE", "true").lower() == "true"
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that required settings are present."""
        if not cls.OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY is required")
        return True
    
    @classmethod
    def get_database_url(cls) -> str:
        """Get the database URL."""
        return cls.DATABASE_URL
    
    @classmethod
    def get_model_config(cls) -> dict:
        """Get model configuration."""
        return {
            "model": cls.MODEL_NAME,
            "temperature": cls.TEMPERATURE,
            "base_url": cls.OPENROUTER_BASE_URL,
            "api_key": cls.OPENROUTER_API_KEY,
        }
