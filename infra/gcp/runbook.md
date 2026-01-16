# GCP Production Runbook

## Deployment

### Prerequisites
- GCP project with billing enabled
- gcloud CLI installed and authenticated
- Terraform (optional, for IaC)

### Initial Setup

1. Create Cloud SQL PostgreSQL instance with pgvector extension
2. Create Cloud Memorystore Redis instance
3. Create Cloud Storage buckets for videos and clips
4. Set up Cloud Run services for API and workers
5. Configure IAM roles and service accounts

### Deployment Steps

```bash
# Set project
gcloud config set project hatchathon-prod

# Deploy API to Cloud Run
gcloud run deploy hatchathon-api \
  --source apps/api \
  --platform managed \
  --region us-central1

# Deploy workers to Cloud Run Jobs
gcloud run jobs create hatchathon-transcribe \
  --source workers/transcribe \
  --platform managed \
  --region us-central1
```

### Monitoring

- CloudLogging for centralized logs
- Cloud Monitoring for metrics and alerts
- Error Reporting for error tracking

## Troubleshooting

See TROUBLESHOOTING.md
