#!/bin/bash
set -e

echo "🌱 Seeding demo data..."

# Check if running in Docker
if command -v docker-compose &> /dev/null && [ -f "infra/docker/docker-compose.yml" ]; then
    echo "Seeding via Docker Compose..."
    docker-compose -f infra/docker/docker-compose.yml exec -T api python scripts/seed_demo_data.py
else
    echo "Seeding locally..."
    cd apps/api
    python scripts/seed_demo_data.py
    cd ../..
fi

echo "✅ Demo data seeded!"
