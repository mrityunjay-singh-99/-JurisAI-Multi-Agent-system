# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Configuration settings for AgentX Framework."""
    openai_api_key: str
    environment: str = "development"
    log_level: str = "INFO"
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.3

    class Config:
        env_file = ".env"
        case_sensitive = True


# Instantiate global settings
settings = Settings()
