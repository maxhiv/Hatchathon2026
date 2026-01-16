# Hatchathon 2026

🎬 Automated vertical clip extraction and ranking platform for long-form video content.

## Overview

Hatchathon automatically:
1. **Transcribes** audio using OpenAI Whisper
2. **Segments** content into clip candidates with pgvector embeddings
3. **Scores** clips using Vertex AI Gemini for ranking and copy
4. **Clips** extracts vertical format videos with FFmpeg
5. **Renders** final compositions with Remotion
6. **Learns** from user feedback to improve rankings

## Project Structure

```
Hatchathon2026/
├── apps/
│   ├── ui/                    # Next.js web app
│   └── api/                   # FastAPI backend
├── workers/                   # Celery task workers
│   ├── transcribe/            # OpenAI Whisper
│   ├── segment/               # Candidate generation + pgvector
│   ├── score/                 # Vertex AI Gemini ranking
│   ├── clipper/               # FFmpeg extraction
│   ├── render/                # Remotion rendering
│   └── trainer/               # ML ranker training
├── packages/                  # Shared code
│   ├── shared/                # TypeScript types
│   ├── prompts/               # Gemini prompt templates
│   └── remotion-templates/    # Video compositions
├── infra/                     # Infrastructure config
│   ├── docker/                # Local dev setup
│   └── gcp/                   # Production deployment
├── docs/                      # Documentation
└── scripts/                   # Development scripts
```

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- FFmpeg

### Local Development

```bash
# Clone and setup
git clone https://github.com/maxiv/Hatchathon2026.git
cd Hatchathon2026

# Run bootstrap script
bash scripts/dev_bootstrap.sh

# Or manually start
docker-compose -f infra/docker/docker-compose.yml up
```

**Access:**
- 🖥️  UI: http://localhost:3000
- 🔌 API: http://localhost:8000
- 📚 API Docs: http://localhost:8000/docs

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Next.js, React, TypeScript |
| **Backend** | FastAPI, Python |
| **Data** | PostgreSQL + pgvector, Redis |
| **ML** | Vertex AI, OpenAI, scikit-learn, XGBoost |
| **Media** | FFmpeg, Remotion |
| **Infra** | Docker, GCP, Cloud Run |

## Documentation

- 📖 [Architecture](docs/ARCHITECTURE.md) - System design overview
- 🚀 [Operations](docs/OPERATIONS.md) - Running and managing services
- 🔧 [Handoff](docs/HANDOFF.md) - Current status and next steps
- 🛠️ [Troubleshooting](docs/TROUBLESHOOTING.md) - Common issues and solutions
- 🔒 [Security](docs/SECURITY.md) - Security guidelines and best practices

## Development Workflow

```bash
# Start all services
docker-compose -f infra/docker/docker-compose.yml up

# View logs
docker-compose -f infra/docker/docker-compose.yml logs -f [service]

# Run migrations
bash scripts/db_migrate.sh

# Seed demo data
bash scripts/seed_demo_data.sh

# Stop services
docker-compose -f infra/docker/docker-compose.yml down
```

## API Endpoints (Core)

- `POST /api/videos/upload` - Upload video
- `GET /api/videos/{id}` - Get video metadata
- `GET /api/videos/{id}/clips` - Get extracted clips
- `POST /api/feedback` - Submit user feedback

## Production Deployment

See [GCP Runbook](infra/gcp/runbook.md) for:
- Cloud SQL setup
- Cloud Run deployment
- Monitoring and logging
- Auto-scaling configuration

## Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test locally
3. Push and create pull request
4. Changes deployed to production on merge to main

## License

MIT License - See LICENSE file

## Contact

For questions or issues, check the [Troubleshooting Guide](docs/TROUBLESHOOTING.md) or create an issue on GitHub.

---

**Built for Hatchathon 2026** 🚀
