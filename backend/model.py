from sentence_transformers import SentenceTransformer
from PIL import Image
from config import settings

class EmbeddingModel:
    def __init__(self):
        # Loads CLIP model (Text <-> Image)
        self.model = SentenceTransformer(settings.MODEL_NAME)

    def get_text_embedding(self, text: str):
        return self.model.encode(text).tolist()

    def get_image_embedding(self, image_path: str):
        image = Image.open(image_path)
        return self.model.encode(image).tolist()

# Singleton instance
ai_model = EmbeddingModel()