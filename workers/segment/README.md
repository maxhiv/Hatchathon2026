# Segment Worker

Celery worker for candidate segment generation and feature extraction.

## Features

- Automatic clip candidate generation from transcriptions
- Feature extraction for ML ranking
- PostgreSQL pgvector integration for semantic search

## Usage

```bash
pip install -r requirements.txt
celery -A worker worker --loglevel=info
```

## Tasks

- `segment.generate`: Generate clip candidates and extract features
