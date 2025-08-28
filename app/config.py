import os
from pydantic import BaseModel

class Settings(BaseModel):
    ENV: str = os.getenv("ENV", "dev")
    DB_URL: str = os.getenv("DB_URL", "memory://local")  # stub DB in utils/db.py
    TRAFFIC_PROVIDER: str = os.getenv("TRAFFIC_PROVIDER", "mock")
    ALLOW_ORIGINS: list[str] = ["*"]
    # external API keys (set in env for prod)
    GOOGLE_MAPS_KEY: str | None = os.getenv("GOOGLE_MAPS_KEY")
    HERE_KEY: str | None = os.getenv("HERE_KEY")
    MAPBOX_KEY: str | None = os.getenv("MAPBOX_KEY")

settings = Settings()
