import os

class Settings:
    PROJECT_NAME: str = "F1 Insight"
    API_V1_STR: str = "/api/v1"
    POSTGRES_URL: str = os.getenv("POSTGRES_URL", "postgresql://user:password@db:5432/f1insight")

settings = Settings()