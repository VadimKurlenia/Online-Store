import os
from dataclasses import dataclass
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    cors_origins: list[str] = ["http://0.0.0.0:8000"]

def get_settings() -> Settings:
    return Settings(database_url=os.getenv("DATABASE_URL", "postgresql+psycopg2://catalog:catalog@catalog-db:5432/catalog"))