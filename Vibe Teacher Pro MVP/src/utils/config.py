import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv
from pathlib import Path

# Find the absolute project root to prevent pathing failures
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

class Settings(BaseSettings):
    """The Industrial Configuration layer for the Super Suit."""
    GEMINI_API_KEY: str
    SUPABASE_URL: str
    SUPABASE_KEY: str
    STRIPE_SECRET_KEY: str
    STRIPE_PRICE_ID: str

    class Config:
        env_file = ".env"
        extra = "ignore"

config = Settings()