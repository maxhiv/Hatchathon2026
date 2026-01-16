# Security Guidelines

## Authentication & Authorization

- Implement JWT-based authentication
- Use secure password hashing (bcrypt)
- Enforce HTTPS in production
- Implement role-based access control (RBAC)

## Data Protection

- Encrypt sensitive data at rest
- Use TLS for all network communication
- Sanitize user inputs to prevent injection
- Implement rate limiting on APIs

## API Security

- Validate all API inputs with Pydantic
- Implement CORS properly (whitelist origins)
- Use API keys for worker-to-worker communication
- Implement request signing for sensitive operations

## Database Security

- Use strong passwords for database access
- Implement least-privilege access controls
- Regular backups with encryption
- Monitor access logs

## Secret Management

### Development
- Use `.env.local` (never commit)
- Store API keys in environment variables
- Example: `cp infra/docker/env.local.example infra/docker/.env.local`

### Production (GCP)
- Use Google Cloud Secret Manager
- Rotate credentials regularly
- Audit secret access

```bash
# Access GCP secrets
gcloud secrets versions access latest --secret="api-key"
```

## Dependency Security

- Keep dependencies updated
- Use `pip-audit` for Python vulnerabilities
- Use `npm audit` for Node.js vulnerabilities
- Regular security scanning in CI/CD

```bash
# Check for vulnerabilities
pip-audit
npm audit
```

## File Upload Security

- Validate file types
- Scan for malware
- Store outside webroot
- Generate unique filenames
- Implement quota limits

## Logging & Monitoring

- Don't log sensitive data
- Use structured logging
- Monitor for suspicious activity
- Set up alerts for security events

## Compliance

- GDPR compliance for user data
- Data retention policies
- User privacy controls
- Terms of Service and Privacy Policy

## Regular Security Tasks

- [ ] Monthly dependency updates
- [ ] Quarterly security review
- [ ] Annual penetration testing
- [ ] Regular credential rotation
