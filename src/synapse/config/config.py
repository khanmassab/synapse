from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    postgres_url: str
    redis_url: str
    jwt_secret: str

    @property
    def postgres_url_sync(self) -> str:
        return self.postgres_url.replace("+asyncpg", "")

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    # model_config = {"env_file": ".env"}

settings = Settings()