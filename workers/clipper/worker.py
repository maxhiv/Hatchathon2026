"""Clipper worker for video cutting and cropping using FFmpeg."""

import os
from celery import Celery

app = Celery(
    'clipper',
    broker=os.getenv('REDIS_URL', 'redis://localhost:6379'),
    backend=os.getenv('REDIS_URL', 'redis://localhost:6379'),
)

app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
)


@app.task(name='clipper.extract')
def extract_and_crop_clip(video_id: str, segment_id: str, start_time: float, end_time: float):
    """
    Extract video segment and crop to vertical format using FFmpeg.
    
    Args:
        video_id: Video identifier
        segment_id: Segment identifier
        start_time: Start time in seconds
        end_time: End time in seconds
    
    Returns:
        Path to extracted vertical video clip
    """
    # TODO: Implement FFmpeg extraction and vertical cropping
    return {
        "video_id": video_id,
        "segment_id": segment_id,
        "clip_url": "gs://bucket/clips/placeholder.mp4",
    }


if __name__ == "__main__":
    app.start()
