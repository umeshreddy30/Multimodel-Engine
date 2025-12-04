import chromadb
from config import settings

# Connect to ChromaDB running in a separate container
client = chromadb.HttpClient(host=settings.CHROMA_HOST, port=settings.CHROMA_PORT)

def get_collection():
    return client.get_or_create_collection(name=settings.COLLECTION_NAME)

def add_items(ids, embeddings, metadatas):
    collection = get_collection()
    collection.add(ids=ids, embeddings=embeddings, metadatas=metadatas)

def search_vectors(query_vector, n_results=5):
    collection = get_collection()
    return collection.query(query_embeddings=[query_vector], n_results=n_results)