"""Score worker using Vertex AI Gemini for ranking and copy generation."""

import os
from celery import Celery

app = Celery(
    'score',
    broker=os.getenv('REDIS_URL', 'redis://localhost:6379'),
    backend=os.getenv('REDIS_URL', 'redis://localhost:6379'),
)

app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
)


@app.task(name='score.rank_and_copy')
def rank_and_generate_copy(video_id: str, segments: list):
    """
    Rank segments and generate copy using Vertex AI Gemini.
    
    Args:
        video_id: Video identifier
        segments: List of candidate segments
    
    Returns:
        Ranked segments with generated copy
    """
    # TODO: Implement Vertex AI Gemini API calls
    return {
        "video_id": video_id,
        "ranked_segments": [],
    }


if __name__ == "__main__":
    app.start()
