import os
from dotenv import load_dotenv

# Load variables from .env file (Go up one level to find it)
load_dotenv("../.env")

class Settings:
    # Database Config
    CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
    CHROMA_PORT = os.getenv("CHROMA_PORT", "8000")
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "multimodal_collection")
    
    # AI Model Config
    MODEL_NAME = os.getenv("MODEL_NAME", "clip-ViT-B-32")
    
    # Data Directory (This was missing!)
    DATA_DIR = os.getenv("DATA_DIR", "../data")

settings = Settings()