# CI/CD Pipeline & Kubernetes Deployment

## GitHub Actions CI/CD Pipeline

### Pipeline Stages

#### 1. Lint and Test
```yaml
- Checkout code
- Set up Python 3.11
- Install dependencies
- Lint with flake8
- Run unit tests with pytest
- SAST scan with Bandit
```

**Tools:**
- **flake8** - Python linting
- **pytest** - Unit testing framework
- **Bandit** - SAST security scanner

**Outputs:**
- Test results
- Bandit security report (JSON)

#### 2. Build Docker Image
```yaml
- Set up Docker Buildx
- Build Docker image
- Cache layers for faster builds
- Upload image artifact
```

**Optimizations:**
- Layer caching with GitHub Actions cache
- Multi-stage build from Dockerfile
- Artifact uploaded for DAST stage

#### 3. DAST Scan
```yaml
- Download Docker image artifact
- Run container
- OWASP ZAP baseline scan
- Upload scan results
```

**Tools:**
- **OWASP ZAP** - Dynamic security testing
- Scans running application
- Detects runtime vulnerabilities

#### 4. Security Scan
```yaml
- Semgrep security analysis
- Multiple rule sets
- Security audit
```

**Tools:**
- **Semgrep** - Static analysis
- Python security rules
- Broad vulnerability detection

### Trigger Conditions
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`

### Artifacts Generated
1. Bandit security report (JSON)
2. ZAP scan report (HTML)
3. Docker image (tar)

---

## Kubernetes Deployment

### Architecture

```
┌─────────────────────────────────────────┐
│         Kubernetes Cluster              │
│                                         │
│  ┌────────────────────────────────┐    │
│  │   ConfigMap                    │    │
│  │   (Environment Variables)      │    │
│  └────────────────────────────────┘    │
│                                         │
│  ┌────────────────────────────────┐    │
│  │   Deployment                   │    │
│  │   ┌──────────┐ ┌──────────┐   │    │
│  │   │  Pod 1   │ │  Pod 2   │   │    │
│  │   │ (API)    │ │ (API)    │   │    │
│  │   └──────────┘ └──────────┘   │    │
│  │   ┌──────────┐                │    │
│  │   │  Pod 3   │                │    │
│  │   │ (API)    │                │    │
│  │   └──────────┘                │    │
│  └────────────────────────────────┘    │
│                 ↓                       │
│  ┌────────────────────────────────┐    │
│  │   Service (ClusterIP)          │    │
│  │   Internal: Port 80            │    │
│  └────────────────────────────────┘    │
│                 ↓                       │
│  ┌────────────────────────────────┐    │
│  │   Service (NodePort)           │    │
│  │   External: Port 30080         │    │
│  └────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

### Components

#### 1. ConfigMap (`k8s/configmap.yaml`)
```yaml
data:
  ENVIRONMENT: "production"
  LOG_LEVEL: "info"
  API_VERSION: "1.0.0"
```

**Purpose:** Environment configuration
**Usage:** Injected into pods

#### 2. Deployment (`k8s/deployment.yaml`)
```yaml
replicas: 3
strategy: RollingUpdate
```

**Features:**
- 3 replicas for high availability
- Rolling update strategy
- Resource limits:
  - Memory: 128Mi request, 256Mi limit
  - CPU: 100m request, 500m limit
- Health probes:
  - Liveness: /health every 30s
  - Readiness: /health every 10s
- Security context:
  - Non-root user (UID 1000)
  - Read-only root filesystem: false
  - Drop all capabilities
- Prometheus annotations:
  - `prometheus.io/scrape: "true"`
  - `prometheus.io/port: "8000"`
  - `prometheus.io/path: "/prometheus"`

#### 3. Services (`k8s/service.yaml`)

**ClusterIP Service:**
- Internal cluster access
- Port: 80 → 8000
- For inter-service communication

**NodePort Service:**
- External access
- Port: 30080 → 8000
- For development/testing

### Deployment Commands

```bash
# Apply all manifests
kubectl apply -f k8s/

# Check status
kubectl get pods
kubectl get services
kubectl get deployments

# View logs
kubectl logs -l app=devops-rest-api --tail=50 -f

# Scale deployment
kubectl scale deployment devops-rest-api --replicas=5

# Access service
kubectl port-forward service/devops-rest-api-service 8000:80
```

### High Availability Features
✅ 3 replicas for redundancy
✅ Health checks for auto-recovery
✅ Rolling updates for zero downtime
✅ Resource limits prevent resource exhaustion
✅ Pod anti-affinity for distribution (can be added)

### Security Hardening
✅ Non-root user
✅ Security context configured
✅ Capabilities dropped
✅ ConfigMap for secrets separation
✅ Network policies (can be added)

### Monitoring Integration
✅ Prometheus scraping configured
✅ Health endpoints for probes
✅ Structured logging to stdout
✅ Metrics exposed per pod

---

## Summary

### CI/CD Benefits
- ✅ Automated testing on every commit
- ✅ Security scanning (SAST + DAST)
- ✅ Consistent build process
- ✅ Fast feedback loop
- ✅ Artifact generation

### Kubernetes Benefits
- ✅ High availability (3 replicas)
- ✅ Self-healing (health checks)
- ✅ Scalability (easy scaling)
- ✅ Resource management
- ✅ Production-ready configuration

### Next Steps
1. Push image to container registry (Docker Hub)
2. Update deployment with registry path
3. Set up Prometheus scraping
4. Configure ingress for production
5. Add horizontal pod autoscaling
