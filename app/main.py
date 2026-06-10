from fastapi import FastAPI
from app.schemas import (
    EmbeddingRequest,
    EmbeddingResponse,
    SimilarityRequest,
    SimilarityResponse,
)
from app.services.embedding_service import get_embedding, get_similarity

app = FastAPI(
    title="APANPS5560 Assignment 1 API",
    description="FastAPI application with spaCy word embedding functionality.",
    version="1.0.0",
)


@app.get("/")
def read_root():
    return {
        "message": "APANPS5560 Assignment 1 FastAPI server is running."
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/embedding", response_model=EmbeddingResponse)
def embedding(request: EmbeddingRequest):
    result = get_embedding(request.word)
    return result


@app.post("/similarity", response_model=SimilarityResponse)
def similarity(request: SimilarityRequest):
    result = get_similarity(request.word1, request.word2)
    return result