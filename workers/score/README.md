# Score Worker

Celery worker for ranking video segments and generating copy using Vertex AI Gemini.

## Features

- LLM-based segment ranking
- Automatic copy generation
- Google Cloud integration

## Usage

```bash
pip install -r requirements.txt
celery -A worker worker --loglevel=info
```

## Tasks

- `score.rank_and_copy`: Rank segments and generate promotional copy
