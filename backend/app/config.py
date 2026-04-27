from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "ShopHub E-Commerce API"
    DEBUG: bool = False
    DATABASE_URL: str = "sqlite+aiosqlite:///./ecommerce.db"
    SECRET_KEY: str = "change-this-to-a-secure-random-key-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
