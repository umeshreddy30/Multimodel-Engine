import os
import glob
import logging
from model import EmbeddingModel
from db import add_items
from config import settings

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Indexer")

def index_images():
    """
    Scans the data directory, generates embeddings, and saves to ChromaDB.
    """
    
    # --- DEBUGGING BLOCK (STARTS HERE) ---
    # This helps us see exactly where the code is looking
    print("\n" + "="*40)
    print(f"DEBUG: Raw Config Path: {settings.DATA_DIR}")
    
    # Convert to absolute path to be 100% sure
    abs_path = os.path.abspath(settings.DATA_DIR)
    print(f"DEBUG: Absolute Path:   {abs_path}")
    
    exists = os.path.exists(abs_path)
    print(f"DEBUG: Folder Exists?   {exists}")
    
    if exists:
        files_in_dir = os.listdir(abs_path)
        print(f"DEBUG: Files found:     {files_in_dir}")
    else:
        print("DEBUG: ❌ THE FOLDER DOES NOT EXIST!")
    print("="*40 + "\n")
    # --- DEBUGGING BLOCK (ENDS HERE) ---

    logger.info(f"Scanning directory: {abs_path}")
    
    # Support multiple formats (Case insensitive workaround)
    image_paths = []
    types = ['*.jpg', '*.jpeg', '*.png', '*.webp', '*.JPG', '*.PNG']
    
    for ext in types:
        # We join the path and the extension to search
        search_pattern = os.path.join(abs_path, ext)
        found = glob.glob(search_pattern)
        image_paths.extend(found)
    
    # Duplicate check
    image_paths = list(set(image_paths))

    if not image_paths:
        logger.warning("No images found! Please check the DEBUG info above.")
        return {
            "status": "empty", 
            "count": 0, 
            "debug_path": abs_path,
            "message": "No .jpg or .png files found in that folder."
        }

    ids = []
    embeddings = []
    metadatas = []

    print(f"Processing {len(image_paths)} images...")

    for path in image_paths:
        filename = os.path.basename(path)
        
        try:
            # Generate Vector
            vector = EmbeddingModel.get_image_embedding(path)
            
            # Skip if file was corrupted or unreadable
            if vector is None:
                print(f"Skipping {filename} (Error reading image)")
                continue

            ids.append(filename)
            embeddings.append(vector)
            # We store the relative path for the frontend
            metadatas.append({"path": path, "filename": filename})
            
            print(f"✔ Indexed: {filename}")
            
        except Exception as e:
            print(f"❌ Error on {filename}: {e}")

    if ids:
        # Batch upload to DB
        add_items(ids, embeddings, metadatas)
        logger.info(f"Successfully indexed {len(ids)} new images.")
        return {"status": "success", "count": len(ids)}
    
    return {"status": "failed", "count": 0}

if __name__ == "__main__":
    # Allow running this script directly for testing
    index_images()