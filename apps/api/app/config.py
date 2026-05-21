from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="void.acme substack suite", alias="APP_NAME")
    environment: str = Field(default="development", alias="APP_ENV")
    database_url: str = Field(default="postgresql://voidacme:voidacme@localhost:5432/voidacme_substack", alias="DATABASE_URL")
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
