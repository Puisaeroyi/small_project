import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    database_url: str = "sqlite:///./data/database.db"
    pdf_output_dir: str = "./output/generated_pdfs"
    max_upload_size: int = 10 * 1024 * 1024  # 10MB
    cors_origins: list = ["*"]  # In production, restrict to specific origins

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create singleton instance
settings = Settings()

# Ensure output directory exists
os.makedirs(settings.pdf_output_dir, exist_ok=True)
