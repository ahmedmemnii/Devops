# Docker Containerization

## Multi-Stage Dockerfile

### Stage 1: Builder
- Base image: `python:3.11-slim`
- Installs dependencies with pip
- Uses --user flag for security
- No cache to reduce size

### Stage 2: Runtime
- Fresh `python:3.11-slim` base
- Creates non-root user (appuser, UID 1000)
- Copies dependencies from builder
- Copies application code
- Runs as non-root user

## Security Features

### 1. Non-Root User
```dockerfile
RUN useradd -m -u 1000 appuser
USER appuser
```
- Prevents privilege escalation
- Follows security best practices
- UID 1000 for consistency

### 2. Multi-Stage Build
- Reduces final image size
- Separates build and runtime environments
- Only includes necessary files

### 3. Health Check
```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
```
- Automatic health monitoring
- Container restart on failure
- 30-second check interval

## Image Statistics
- **Base Image:** python:3.11-slim (~120MB)
- **Final Image:** ~200MB (optimized)
- **Layers:** Efficiently cached
- **Build Time:** ~30 seconds

## docker-compose.yml
```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=development
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
    restart: unless-stopped
```

## Usage

### Build
```bash
docker build -t devops-rest-api:latest .
```

### Run
```bash
docker run -d -p 8000:8000 devops-rest-api:latest
```

### Docker Compose
```bash
docker-compose up -d
docker-compose logs -f
docker-compose down
```

## .dockerignore
Excludes unnecessary files:
- `__pycache__/`
- `.git/`
- `.pytest_cache/`
- `venv/`
- Documentation files

## Best Practices Implemented
✅ Multi-stage build
✅ Non-root user
✅ Minimal base image
✅ Health checks
✅ Layer caching optimization
✅ .dockerignore for smaller context
✅ Explicit port exposure
✅ Environment variable support
