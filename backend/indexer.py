import os
import glob
from model import ai_model
from db import add_items
from config import settings

def index_images():
    print(f"Scanning images in {settings.IMAGE_DIR}...")
    image_paths = glob.glob(os.path.join(settings.IMAGE_DIR, "*.jpg")) + \
                  glob.glob(os.path.join(settings.IMAGE_DIR, "*.png"))
    
    if not image_paths:
        print("No images found to index.")
        return

    ids = []
    embeddings = []
    metadatas = []

    for path in image_paths:
        filename = os.path.basename(path)
        print(f"Processing: {filename}")
        try:
            vector = ai_model.get_image_embedding(path)
            
            ids.append(filename)
            embeddings.append(vector)
            metadatas.append({"path": path, "filename": filename})
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    if ids:
        add_items(ids, embeddings, metadatas)
        print(f"Successfully indexed {len(ids)} images.")

if __name__ == "__main__":
    index_images()