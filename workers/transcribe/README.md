# Transcribe Worker

Celery worker for transcribing audio using OpenAI Whisper API.

## Features

- Async audio transcription
- Multiple language support
- Redis-based task queue

## Usage

```bash
pip install -r requirements.txt
celery -A worker worker --loglevel=info
```

## Tasks

- `transcribe.process`: Main transcription task
