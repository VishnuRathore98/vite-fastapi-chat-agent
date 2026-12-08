from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRY_MINUTES: int
    OPENROUTER_MODEL: str
    OPENROUTER_API_KEY: str


settings = Settings(_env_file=".env")
