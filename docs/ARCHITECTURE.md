# Architecture

## System Overview

Hatchathon is a distributed video processing platform that automatically extracts, ranks, and renders vertical format clips from long-form video content.

### Components

#### Frontend (Next.js UI)
- Video upload interface
- Real-time transcription display
- Clip ranking and preview
- Feedback collection (thumbs up/down)

#### Backend API (FastAPI)
- Video and metadata management
- Task orchestration
- User management
- Analytics and reporting

#### Processing Workers (Celery)

1. **Transcribe**: OpenAI Whisper audio transcription
2. **Segment**: Candidate clip generation + pgvector embedding
3. **Score**: Vertex AI Gemini ranking + copy generation
4. **Clipper**: FFmpeg video extraction + vertical cropping
5. **Render**: Remotion video composition
6. **Trainer**: Custom ML ranker training from feedback

#### Infrastructure

- **Database**: PostgreSQL with pgvector for semantic search
- **Cache/Queue**: Redis for Celery task queue
- **Storage**: Google Cloud Storage for media
- **Deployment**: Docker Compose (dev) / Cloud Run (prod)

## Data Flow

1. User uploads video → API stores metadata
2. Transcribe worker extracts audio transcription
3. Segment worker generates candidate clips + embeddings
4. Score worker ranks candidates and generates copy
5. Clipper extracts vertical video clips
6. Render worker composes final videos with styling
7. User provides feedback → Trainer improves model

## Technology Stack

- **Frontend**: Next.js, React, TypeScript
- **Backend**: FastAPI, Python
- **Data**: PostgreSQL, pgvector, Redis
- **ML**: Vertex AI, OpenAI, scikit-learn, XGBoost
- **Media**: FFmpeg, Remotion
- **Infra**: Docker, GCP, Kubernetes (optional)
