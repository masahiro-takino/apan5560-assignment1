import spacy

try:
    nlp = spacy.load("en_core_web_md")
except OSError as exc:
    raise RuntimeError(
        "spaCy model 'en_core_web_md' is not installed. "
        "Run: python -m spacy download en_core_web_md"
    ) from exc


def get_embedding(word: str) -> dict:
    doc = nlp(word)

    if len(doc) == 0:
        return {
            "word": word,
            "has_vector": False,
            "vector_length": 0,
            "embedding": [],
        }

    vector = doc.vector

    return {
        "word": word,
        "has_vector": bool(doc.has_vector),
        "vector_length": len(vector),
        "embedding": vector.tolist(),
    }


def get_similarity(word1: str, word2: str) -> dict:
    doc1 = nlp(word1)
    doc2 = nlp(word2)

    similarity_score = doc1.similarity(doc2)

    return {
        "word1": word1,
        "word2": word2,
        "similarity": float(similarity_score),
    }