# Operations Guide

## Local Development

### Prerequisites
- Docker and Docker Compose
- Python 3.11+
- Node.js 18+
- FFmpeg

### Quick Start

```bash
# Clone repository
git clone https://github.com/maxhiv/Hatchathon2026.git
cd Hatchathon2026

# Copy environment file
cp infra/docker/env.local.example infra/docker/.env.local

# Start services
docker-compose -f infra/docker/docker-compose.yml up

# Access applications
# UI: http://localhost:3000
# API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Running Individual Services

```bash
# API only
cd apps/api
pip install -r requirements.txt
python main.py

# UI only
cd apps/ui
npm install
npm run dev

# Workers
cd workers/transcribe
pip install -r requirements.txt
celery -A worker worker --loglevel=info
```

## Database Management

### Migrations
```bash
./scripts/db_migrate.sh
```

### Seed Demo Data
```bash
./scripts/seed_demo_data.sh
```

## Monitoring

### Logs
```bash
docker-compose -f infra/docker/docker-compose.yml logs -f [service-name]
```

### Worker Tasks
```bash
# View Redis queue
redis-cli

# Monitor Celery
celery -A workers.transcribe.worker inspect active
```

## Backup & Recovery

### Database Backup
```bash
pg_dump -U hatchathon -h localhost hatchathon > backup.sql
```

### Restore
```bash
psql -U hatchathon -h localhost hatchathon < backup.sql
```
