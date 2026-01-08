from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    GITHUB_API_BASE: str = "https://api.github.com"

    class Config:
        env_file = ".env"

settings = Settings()
