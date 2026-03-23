"""应用配置"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置类"""
    
    # PostgreSQL
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/interview_db"
    DATABASE_URL_ASYNC: str = "postgresql+asyncpg://user:password@localhost:5432/interview_db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_URL_ASYNC: str = "redis://localhost:6379/0"
    
    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # OpenAI
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-3.5-turbo"
    
    # Judge0 (代码运行)
    JUDGE0_API_KEY: str = ""
    JUDGE0_URL: str = "https://api.judge0.com"
    
    # 应用配置
    APP_NAME: str = "AI Interview API"
    DEBUG: bool = False
    
    # 缓存配置
    CACHE_TTL: int = 300  # 5 minutes
    SESSION_TTL: int = 3600  # 1 hour
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
