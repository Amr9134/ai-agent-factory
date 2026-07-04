from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Agent Factory"
    DATABASE_URL: str = "postgresql://postgres:postgres@postgres:5432/agentfactory"
    REDIS_URL: str = "redis://redis:6379/0"
    SECRET_KEY: str = "supersecretkeychangeit"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    OPENAI_API_KEY: str = ""

settings = Settings()