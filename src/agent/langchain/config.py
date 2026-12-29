from functools import lru_cache
from typing import Literal
from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra = "ignore"
    )

    llm_provider : Literal["openai", "ollama"] = "ollama"

    openai_api_key : SecretStr | None = None
    openai_model : str = "gpt-4.1-mini"

    ollama_base_url : str = "http://localhost:11434"
    ollama_model: str = "qwen2.5-coder:3b"

    @model_validator(mode = "after")
    def validate_provider_configuration(self):
        if self.llm_provider == "openai" and not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required for OpenAI")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()

