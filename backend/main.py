from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from model import ai_model
from db import search_vectors
from indexer import index_images

app = FastAPI(title="Multimodal Search Engine")

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5

@app.post("/search")
async def search(request: SearchRequest):
    # 1. Convert text query to vector
    query_vector = ai_model.get_text_embedding(request.query)
    
    # 2. Search database
    results = search_vectors(query_vector, request.top_k)
    
    # 3. Format response
    response = []
    if results['ids']:
        for i in range(len(results['ids'][0])):
            response.append({
                "id": results['ids'][0][i],
                "score": results['distances'][0][i],
                "metadata": results['metadatas'][0][i]
            })
    return response

@app.post("/trigger-indexing")
async def trigger_index():
    # In production, this should be a background task (Celery/Redis)
    index_images()
    return {"status": "Indexing started"}