from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "GlobeGuide AI"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Frontend URLs for CORS
    FRONTEND_URL: str = "http://localhost:5173"
    FRONTEND_PRODUCTION_URL: str = "https://your-frontend-url.vercel.app"
    
    # API Keys
    GROQ_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    TAVILY_API_KEY: str = ""
    GNEWS_API_KEY: str = ""
    UNSPLASH_ACCESS_KEY: str = ""
    
    # Security
    SECRET_KEY: str = ""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
