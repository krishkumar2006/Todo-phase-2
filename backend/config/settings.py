from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    database_url: str = "sqlite+aiosqlite:///./todo_app.db"
    better_auth_secret: str = "fallback-test-secret-key-change-in-production"
    better_auth_url: Optional[str] = None
    debug: bool = False
    
    class Config:
        env_file = ".env"  # Load from .env file if it exists
        env_prefix = ""  # Use no prefix for environment variables

# Create a single instance of settings
settings = Settings()