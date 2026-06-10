from pydantic import BaseModel
from typing import List


class EmbeddingRequest(BaseModel):
    word: str


class EmbeddingResponse(BaseModel):
    word: str
    has_vector: bool
    vector_length: int
    embedding: List[float]


class SimilarityRequest(BaseModel):
    word1: str
    word2: str


class SimilarityResponse(BaseModel):
    word1: str
    word2: str
    similarity: float