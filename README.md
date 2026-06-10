# APANPS5560 Assignment 1

FastAPI application with spaCy word embedding functionality.

## Student

Masahiro Takino

## GitHub Repository

https://github.com/masahiro-takino/apan5560-assignment1

## Endpoints

- GET `/`
- GET `/health`
- POST `/embedding`
- POST `/similarity`

## Local Run Instructions

```bash
uv sync
uv run python -m spacy download en_core_web_md
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Docker Run Instructions

```bash
docker build -t apan5560-assignment1 .
docker run -p 8000:8000 apan5560-assignment1
```

## Example Request: Embedding

```bash
curl -X POST "http://127.0.0.1:8000/embedding" \
  -H "Content-Type: application/json" \
  -d '{"word": "finance"}'
```

## Example Request: Similarity

```bash
curl -X POST "http://127.0.0.1:8000/similarity" \
  -H "Content-Type: application/json" \
  -d '{"word1": "finance", "word2": "investment"}'
```