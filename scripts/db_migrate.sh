#!/bin/bash
set -e

echo "🗄️  Running database migrations..."

# Check if running in Docker
if command -v docker-compose &> /dev/null && [ -f "infra/docker/docker-compose.yml" ]; then
    echo "Running migrations via Docker Compose..."
    docker-compose -f infra/docker/docker-compose.yml exec -T api python -m alembic upgrade head
else
    echo "Running migrations locally..."
    cd apps/api
    python -m alembic upgrade head
    cd ../..
fi

echo "✅ Migrations complete!"
