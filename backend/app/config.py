from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    huggingface_token: str = ""
    assemblyai_api_key: str = ""
    gladia_api_key: str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()

