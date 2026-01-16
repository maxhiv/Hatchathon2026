# Troubleshooting Guide

## Common Issues

### Docker Compose Won't Start

**Problem**: Port already in use
```bash
# Find process using port
lsof -i :3000
# Kill process
kill -9 <PID>
```

**Problem**: Out of disk space
```bash
docker system prune -a
docker volume prune
```

### Database Connection Issues

**Problem**: PostgreSQL not reachable
```bash
# Check if container is running
docker-compose ps

# Check logs
docker-compose logs postgres

# Verify credentials in .env
cat infra/docker/.env
```

**Problem**: Migration failures
```bash
# Reset database
docker-compose down -v postgres
docker-compose up postgres

# Run migrations
./scripts/db_migrate.sh
```

### Worker Issues

**Problem**: Celery tasks not being picked up
```bash
# Check Redis connection
redis-cli ping

# Verify worker is running
docker-compose logs transcribe-worker

# Check Celery queue
celery -A worker inspect active
```

**Problem**: Out of memory
```bash
# Increase Docker memory limits
# Edit docker-compose.yml, add to service:
# deploy:
#   resources:
#     limits:
#       memory: 4G
```

### API Issues

**Problem**: CORS errors
- Check ALLOWED_ORIGINS in env
- Verify frontend URL matches

**Problem**: Authentication failures
- Verify JWT_SECRET is set
- Check token expiration

### UI Issues

**Problem**: API connection refused
- Verify NEXT_PUBLIC_API_URL points to correct endpoint
- Check if API is running on expected port
- Review browser console for errors

**Problem**: Module not found
```bash
cd apps/ui
npm install
npm run build
```

## Debug Mode

Enable verbose logging:
```bash
# API
export DEBUG=true
export LOG_LEVEL=debug

# Workers
celery -A worker worker --loglevel=debug

# Docker
docker-compose --verbose up
```

## Getting Help

1. Check logs: `docker-compose logs [service]`
2. Review error messages carefully
3. Check documentation in `/docs/`
4. Search GitHub issues
5. Create detailed bug report with:
   - Steps to reproduce
   - Error messages
   - System info (OS, Docker version, etc.)
   - Relevant logs
