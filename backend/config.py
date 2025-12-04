import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
    CHROMA_PORT = int(os.getenv("CHROMA_PORT", 8000))
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "multimodal_collection")
    MODEL_NAME = os.getenv("MODEL_NAME", "clip-ViT-B-32")
    IMAGE_DIR = "/data" # Mapped volume in Docker

settings = Settings()