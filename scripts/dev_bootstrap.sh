#!/bin/bash
set -e

echo "🚀 Hatchathon Development Bootstrap"
echo "===================================="

# Check prerequisites
echo "📦 Checking prerequisites..."

if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose not found. Please install Docker Compose."
    exit 1
fi

echo "✅ Docker and Docker Compose found"

# Create environment file if it doesn't exist
if [ ! -f "infra/docker/.env.local" ]; then
    echo "📝 Creating .env.local from example..."
    cp infra/docker/env.local.example infra/docker/.env.local
    echo "⚠️  Please edit infra/docker/.env.local with your API keys"
fi

# Build and start containers
echo "🐳 Starting Docker containers..."
docker-compose -f infra/docker/docker-compose.yml build
docker-compose -f infra/docker/docker-compose.yml up -d

echo "⏳ Waiting for services to be ready..."
sleep 5

# Run migrations
echo "🗄️  Running database migrations..."
docker-compose -f infra/docker/docker-compose.yml exec -T api python -m alembic upgrade head || true

# Seed demo data
echo "🌱 Seeding demo data..."
docker-compose -f infra/docker/docker-compose.yml exec -T api python scripts/seed_demo_data.py || true

echo ""
echo "✅ Bootstrap complete!"
echo ""
echo "📍 Access URLs:"
echo "   UI:  http://localhost:3000"
echo "   API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "📚 Next steps:"
echo "   1. Edit infra/docker/.env.local with your configuration"
echo "   2. Check docker-compose logs: docker-compose -f infra/docker/docker-compose.yml logs -f"
echo "   3. Read OPERATIONS.md for more commands"
