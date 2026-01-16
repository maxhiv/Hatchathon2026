"""Transcription worker using OpenAI Whisper."""

import os
from celery import Celery
from pydantic import BaseModel

# Initialize Celery
app = Celery(
    'transcribe',
    broker=os.getenv('REDIS_URL', 'redis://localhost:6379'),
    backend=os.getenv('REDIS_URL', 'redis://localhost:6379'),
)

app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)


class TranscriptionRequest(BaseModel):
    """Transcription task request."""
    video_id: str
    audio_url: str
    language: str = "en"


@app.task(name='transcribe.process')
def transcribe_audio(video_id: str, audio_url: str, language: str = "en"):
    """
    Transcribe audio using OpenAI Whisper.
    
    Args:
        video_id: Unique video identifier
        audio_url: URL to audio file
        language: Language code (default: 'en')
    
    Returns:
        Transcription text and metadata
    """
    # TODO: Implement Whisper API call
    return {
        "video_id": video_id,
        "text": "transcription placeholder",
        "language": language,
    }


if __name__ == "__main__":
    app.start()
