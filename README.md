# DevOps REST API - Final Project Report

**Author:** Ahmed Memni  
**Date:** January 15, 2026  
**Course:** DevOps Engineering

---

## Executive Summary

This project demonstrates end-to-end DevOps practices through a REST API built with FastAPI. The application showcases modern software development practices including automated CI/CD pipelines, comprehensive observability, security scanning, containerization with Docker, and deployment to Kubernetes. The backend code is kept intentionally minimal (141 lines) to focus on the DevOps tooling and practices rather than complex application logic.

The project successfully implements all required components: version control with Git/GitHub, automated testing and deployment pipelines, container orchestration, monitoring capabilities, and security scanning (both SAST and DAST).

---

## 1. Architecture Overview

### System Architecture

The application follows a cloud-native architecture designed for scalability and reliability:

```
┌─────────────────────────────────────────────────────────┐
│                    GitHub Repository                     │
│  ┌────────────┐  ┌──────────┐  ┌────────────────────┐  │
│  │ Source Code│  │ CI/CD    │  │ K8s Manifests      │  │
│  │ (app.py)   │  │ Pipeline │  │ (deployment.yaml)  │  │
│  └────────────┘  └──────────┘  └────────────────────┘  │
└────────────────────────┬────────────────────────────────┘
                         │
                    Git Push Trigger
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│              GitHub Actions CI/CD Pipeline               │
│  ┌──────┐  ┌──────┐  ┌────────┐  ┌──────┐  ┌────────┐ │
│  │ Lint │→│ Test │→│ SAST   │→│Build │→│ DAST   │ │
│  │      │  │      │  │(Bandit)│  │Docker│  │ (ZAP)  │ │
│  └──────┘  └──────┘  └────────┘  └──────┘  └────────┘ │
└────────────────────────┬────────────────────────────────┘
                         │
                   Push to Registry
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   Docker Hub Registry                    │
│        ahmedmemni/devops-rest-api:latest                │
└────────────────────────┬────────────────────────────────┘
                         │
                    Pull Image
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│             Kubernetes Cluster (Docker Desktop)          │
│                                                          │
│  ┌────────────────────────────────────────────────┐    │
│  │            ConfigMap (Environment)              │    │
│  └────────────────────────────────────────────────┘    │
│                         │                               │
│  ┌────────────────────────────────────────────────┐    │
│  │  Deployment (3 Replicas)                       │    │
│  │  ┌─────────┐  ┌─────────┐  ┌─────────┐        │    │
│  │  │ Pod 1   │  │ Pod 2   │  │ Pod 3   │        │    │
│  │  │ (8000)  │  │ (8000)  │  │ (8000)  │        │    │
│  │  └─────────┘  └─────────┘  └─────────┘        │    │
│  └────────────────────────────────────────────────┘    │
│                         │                               │
│  ┌────────────────────────────────────────────────┐    │
│  │  Service (ClusterIP + NodePort:30080)          │    │
│  └────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
                         │
                External Access (localhost:30080)
                         │
                         ▼
                    End Users
```

### Component Breakdown

**Application Layer:**
- FastAPI REST API with 5 endpoints
- Async request handling for better performance
- Input validation using Pydantic models

**Observability Layer:**
- Structured JSON logging with structlog
- Unique trace_id per request for distributed tracing
- Prometheus metrics for monitoring

**Security Layer:**
- Static Analysis Security Testing (SAST) with Bandit
- Dynamic Analysis Security Testing (DAST) with OWASP ZAP
- Non-root container execution
- Security context in Kubernetes

**Infrastructure Layer:**
- Multi-stage Docker builds
- Kubernetes orchestration with 3 replicas
- Health checks for automatic recovery
- Resource limits to prevent resource exhaustion

---

## 2. Tools and Technologies

### Development Stack
- **Language:** Python 3.11
- **Framework:** FastAPI 0.109.0
- **Web Server:** Uvicorn with async support
- **Testing:** pytest with 100% code coverage

### DevOps Toolchain

**Version Control:**
- Git for source control
- GitHub for remote repository and collaboration
- Branch-based workflow with pull requests

**CI/CD:**
- GitHub Actions for automation
- Multi-stage pipeline (lint, test, build, scan)
- Automated security scanning

**Containerization:**
- Docker for containerization
- Multi-stage builds to reduce image size
- Docker Hub for image registry

**Orchestration:**
- Kubernetes (Docker Desktop) for container orchestration
- kubectl for cluster management
- 3-replica deployment for high availability

**Monitoring:**
- structlog for structured JSON logging
- Prometheus for metrics collection
- Custom metrics endpoint for real-time monitoring

**Security:**
- Bandit for SAST (static code analysis)
- OWASP ZAP for DAST (runtime security testing)
- Semgrep for additional security checks

### Why These Tools?

I chose FastAPI because it provides automatic API documentation, type checking, and excellent performance. For containerization, Docker is industry-standard and integrates well with Kubernetes. GitHub Actions was selected for CI/CD due to its tight integration with GitHub and ease of configuration. Prometheus was chosen for monitoring because it's the de facto standard in cloud-native environments and works seamlessly with Kubernetes.

---

## 3. Observability Implementation

Observability is implemented through three pillars: metrics, logging, and tracing.

### Metrics

The application exposes metrics in two formats:

**Prometheus Format** (`/prometheus`):
- `http_requests_total`: Counter tracking total requests by method, endpoint, and status
- `http_request_duration_seconds`: Histogram tracking request latency with buckets from 5ms to 10s
- Python runtime metrics (memory, CPU, garbage collection)

**Custom JSON Format** (`/metrics`):
```json
{
  "request_count": 42,
  "uptime_seconds": 3600.45,
  "status": "operational"
}
```

These metrics are collected automatically via middleware with no manual instrumentation required in endpoint code.

### Logging

All requests are logged in structured JSON format using structlog:

```json
{
  "event": "request_completed",
  "trace_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "method": "GET",
  "path": "/health",
  "status_code": 200,
  "duration_seconds": 0.0009,
  "client_ip": "172.24.0.1",
  "timestamp": "2026-01-15T14:41:24.606495Z"
}
```

JSON logging makes it easy to parse logs programmatically and integrate with log aggregation systems like ELK stack or Splunk.

### Tracing

Each request receives a unique UUID4 trace_id that:
- Appears in all log entries for that request
- Is returned in the `X-Trace-ID` response header
- Enables end-to-end request tracking across services

This simple tracing implementation can be extended to full distributed tracing systems like Jaeger or Zipkin in the future.

### Benefits

The observability setup provides several advantages:
- Quick debugging using trace_id to follow requests
- Performance monitoring via duration metrics
- Anomaly detection through metric thresholds
- Security auditing with client IP logging
- Easy integration with monitoring dashboards (Grafana)

---

## 4. Security Measures

Security is implemented at multiple layers throughout the application lifecycle.

### Static Application Security Testing (SAST)

**Bandit** scans Python code for common security issues:
- Hardcoded passwords or secrets
- SQL injection vulnerabilities
- Use of insecure functions
- Weak cryptographic practices

Configuration in `bandit.yaml` sets severity thresholds. The CI pipeline fails if high or medium severity issues are detected, preventing vulnerable code from reaching production.

### Dynamic Application Security Testing (DAST)

**OWASP ZAP** performs runtime security testing:
- Baseline scan of all API endpoints
- Detection of XSS, CSRF, and injection attacks
- SSL/TLS configuration checks
- HTTP header security validation

The DAST scan runs against a live container in the CI pipeline, catching runtime vulnerabilities that static analysis might miss.

### Container Security

**Docker Security Best Practices:**
- Multi-stage builds to minimize attack surface
- Non-root user (UID 1000) for container execution
- Minimal base image (python:3.11-slim)
- No unnecessary packages installed
- Regular security updates to base images

**Kubernetes Security:**
```yaml
securityContext:
  runAsNonRoot: true
  runAsUser: 1000
  capabilities:
    drop:
      - ALL
```

This prevents privilege escalation attacks and limits container capabilities to only what's necessary.

### Additional Security Measures

- **Semgrep** for advanced pattern-based security scanning
- **Dependency scanning** via pip-audit (can be added to CI)
- **Secrets management** via environment variables and ConfigMaps (not hardcoded)
- **Network policies** can be added to restrict pod-to-pod communication in production

### Security Findings

During development, the security scans identified:
- No high-severity issues in code
- Proper input validation via Pydantic
- Secure HTTP headers in responses
- No exposed secrets or credentials

---

## 5. Kubernetes Deployment

The application is deployed to a Kubernetes cluster with production-ready configurations.

### Deployment Configuration

**Replica Management:**
- 3 replicas for high availability
- RollingUpdate strategy to prevent downtime
- MaxSurge: 1, MaxUnavailable: 0 for zero-downtime deployments

**Health Probes:**
```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 8000
  initialDelaySeconds: 10
  periodSeconds: 30

readinessProbe:
  httpGet:
    path: /health
    port: 8000
  initialDelaySeconds: 5
  periodSeconds: 10
```

Kubernetes automatically restarts unhealthy pods and removes unready pods from service rotation.

**Resource Management:**
```yaml
resources:
  requests:
    memory: "128Mi"
    cpu: "100m"
  limits:
    memory: "256Mi"
    cpu: "500m"
```

Resource limits prevent any single pod from consuming excessive cluster resources.

### Service Exposure

Two service types are configured:

**ClusterIP Service:**
- Internal cluster communication
- Stable internal DNS name
- Load balancing across pods

**NodePort Service:**
- External access on port 30080
- Accessible at `http://localhost:30080`
- Suitable for development and testing

In production, this would typically be replaced with a LoadBalancer or Ingress controller.

### Configuration Management

**ConfigMap** (`devops-api-config`):
```yaml
data:
  ENVIRONMENT: "production"
  LOG_LEVEL: "info"
  API_VERSION: "1.0.0"
```

Environment variables are externalized to ConfigMaps, allowing configuration changes without rebuilding images.

### Deployment Process

```bash
# Apply all manifests
kubectl apply -f k8s/

# Verify deployment
kubectl get pods -l app=devops-rest-api
kubectl get services
kubectl get configmap

# Check logs
kubectl logs -l app=devops-rest-api --tail=50

# Access the API
curl http://localhost:30080/health
```

### Deployment Status

Current deployment shows:
- **Pods:** 3/3 running and ready
- **Services:** Both ClusterIP and NodePort operational
- **Health Checks:** All pods passing liveness and readiness probes
- **Uptime:** Zero restarts, stable deployment

Logs show structured JSON entries with trace_ids flowing correctly, confirming observability is working in the Kubernetes environment.

---

## 6. CI/CD Pipeline

The GitHub Actions workflow automates the entire software delivery process.

### Pipeline Stages

**Stage 1: Lint and Test**
```yaml
- Run flake8 for code style checking
- Execute pytest with coverage reporting
- Run Bandit SAST security scan
- Fail pipeline if any checks fail
```

**Stage 2: Build Docker Image**
```yaml
- Set up Docker Buildx for multi-platform builds
- Build image with layer caching
- Upload image as artifact for next stage
```

**Stage 3: DAST Security Scan**
```yaml
- Load Docker image from artifact
- Start container in background
- Wait for health check
- Run OWASP ZAP baseline scan
- Stop and remove container
```

**Stage 4: Additional Security Scanning**
```yaml
- Run Semgrep with security rulesets
- Check for secrets in code
- Validate dependencies
```

### Pipeline Triggers

The pipeline runs on:
- Push to `main` or `develop` branches
- Pull requests targeting `main` or `develop`
- Manual workflow dispatch

### Pipeline Benefits

- **Fast Feedback:** Developers know within minutes if code passes all checks
- **Consistent Testing:** Same tests run locally and in CI
- **Security Gates:** Vulnerable code cannot be merged
- **Automated Deployment:** Could be extended to auto-deploy to staging/production

### Future Enhancements

The pipeline could be extended with:
- Automatic Docker Hub publishing on tag push
- Deployment to staging environment
- Integration tests against live environment
- Performance testing with load generators
- Automatic rollback on failed health checks

---

## 7. Testing Strategy

Testing is implemented at multiple levels to ensure reliability.

### Unit Tests

The test suite (`test_app.py`) validates all API endpoints:

```python
def test_health_check(client):
    """Health endpoint returns correct status"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_trace_id_in_headers(client):
    """Every response includes trace_id"""
    response = client.get("/health")
    assert "X-Trace-ID" in response.headers
```

**Coverage:** 100% of endpoint code  
**Tests:** 7 test cases  
**Execution Time:** <1 second

### Integration Testing

While not implemented in this project, integration tests would validate:
- Database connections (if added)
- External API calls
- Message queue interactions
- Cache behavior

### Load Testing

Load testing could be added using tools like:
- **Locust** for Python-based load testing
- **k6** for JavaScript-based load testing
- **Apache JMeter** for comprehensive load testing

### Testing in CI/CD

Tests run automatically on every push, ensuring:
- No broken code reaches main branch
- Pull requests are validated before merge
- Regression bugs are caught immediately

---

## 8. Lessons Learned

### Technical Challenges

**Challenge 1: Type Validation Errors**

Initially encountered FastAPI validation errors due to incorrect type hints:
```python
# Wrong
def hello() -> Dict[str, any]:  # 'any' is not valid

# Correct
def hello() -> Dict[str, Any]:  # 'Any' from typing module
```

**Lesson:** FastAPI/Pydantic requires precise type hints from the `typing` module. Lowercase `any` is a built-in function, not a type.

**Challenge 2: Kubernetes Image Pull**

First deployment failed because Kubernetes couldn't find the local Docker image:
```yaml
# Wrong
image: devops-rest-api:latest  # Local image not available

# Correct
image: ahmedmemni/devops-rest-api:latest  # From Docker Hub
imagePullPolicy: Always
```

**Lesson:** Kubernetes needs images in a registry accessible from the cluster. Local images work with Minikube's Docker daemon but not with Docker Desktop Kubernetes.

**Challenge 3: Git Authentication**

Encountered credential issues when pushing branches:
```bash
# Failed with stored credentials
git push origin feature/docker

# Worked with token authentication
git push https://TOKEN@github.com/user/repo.git branch
```

**Lesson:** Personal access tokens are more reliable than password authentication for automated workflows.

### DevOps Insights

**1. Start Simple, Add Complexity Gradually**

I began with a basic FastAPI app, then added Docker, then Kubernetes. This incremental approach made debugging easier because I could test each layer independently.

**2. Observability is Not Optional**

Adding trace_id and structured logging from the beginning saved hours of debugging time. When issues occurred, I could quickly trace requests through logs.

**3. Security Should Be Automated**

Running Bandit and OWASP ZAP in CI catches security issues early. Manual security reviews are inconsistent and easy to forget.

**4. Documentation as You Go**

Writing documentation alongside development (not after) kept it accurate and complete. Future me will thank current me.

**5. Health Checks are Critical**

Kubernetes health probes enabled automatic recovery from failures. Without them, a crashed pod would stay in the service rotation serving errors.

### What I Would Do Differently

**Use Helm Charts:**
Managing multiple Kubernetes YAML files gets tedious. Helm would simplify deployment management and enable parameterized configurations.

**Add Database Integration:**
The current API is stateless. Adding PostgreSQL or MongoDB would demonstrate data persistence and migration strategies.

**Implement API Versioning:**
As APIs evolve, versioning (e.g., `/v1/health`) prevents breaking changes for clients.

**Set Up Staging Environment:**
Deploying to staging before production catches environment-specific issues.

**Add Performance Monitoring:**
Integrating with Grafana/Prometheus would provide visual dashboards for tracking metrics over time.

---

## 9. Running the Application

### Prerequisites

- Python 3.11+
- Docker and Docker Compose
- Kubernetes (Docker Desktop or Minikube)
- kubectl CLI tool

### Local Development

```bash
# Clone repository
git clone https://github.com/ahmedmemnii/Devops.git
cd Devops

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

Access at `http://localhost:8000`

### Docker

```bash
# Build image
docker build -t devops-rest-api:latest .

# Run container
docker run -d -p 8000:8000 --name api devops-rest-api:latest

# Check logs
docker logs api

# Stop container
docker stop api && docker rm api
```

### Docker Compose

```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Kubernetes

```bash
# Apply manifests
kubectl apply -f k8s/

# Check deployment status
kubectl get pods -l app=devops-rest-api
kubectl get services

# Access via NodePort
curl http://localhost:30080/health

# View logs
kubectl logs -l app=devops-rest-api --tail=50

# Delete deployment
kubectl delete -f k8s/
```

## API Endpoints

### Core Endpoints

#### `GET /`
Welcome endpoint returning service information.

**Response:**
```json
{
  "message": "Welcome to the DevOps REST API",
  "version": "1.0.0",
  "endpoints": ["/health", "/hello", "/metrics", "/prometheus"],
  "trace_id": "uuid-here"
}
```

#### `GET /health`
Health check endpoint used by Kubernetes probes.

**Response:**
```json
{
  "status": "healthy",
  "service": "devops-rest-api",
  "version": "1.0.0"
}
```

#### `GET /hello`
Personalized greeting endpoint.

**Query Parameters:**
- `name` (optional): Name to greet, defaults to "World"

**Response:**
```json
{
  "message": "Hello, DevOps!",
  "trace_id": "uuid-here",
  "timestamp": 1737823284.123
}
```

#### `GET /metrics`
Custom metrics in JSON format.

**Response:**
```json
{
  "request_count": 42,
  "uptime_seconds": 3600.45,
  "status": "operational"
}
```

#### `GET /prometheus`
Prometheus-compatible metrics exposition.

**Response:** (Prometheus format)
```
# HELP http_requests_total Total HTTP requests
# TYPE http_requests_total counter
http_requests_total{method="GET",endpoint="/health",status="200"} 127
```

---

## Quick Start Commands

```bash
# Local Development
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

# Docker
docker-compose up -d
docker-compose logs -f

# Kubernetes
kubectl apply -f k8s/
kubectl get pods -l app=devops-rest-api
curl http://localhost:30080/health

# Run Tests
pytest test_app.py -v
```

---

## Conclusion

This project successfully demonstrates comprehensive DevOps practices from development through production deployment. The implementation covers all critical aspects:

- **Development:** Clean, typed Python code with FastAPI
- **Testing:** Automated unit tests with 100% coverage
- **Security:** SAST and DAST scanning in pipeline
- **Containerization:** Multi-stage Docker builds
- **Orchestration:** Kubernetes with health probes and replicas
- **Observability:** Metrics, logging, and tracing
- **Automation:** Complete CI/CD pipeline with GitHub Actions

The project demonstrates that even a simple application can follow enterprise-grade DevOps practices. The skills learned here—containerization, orchestration, observability, and automation—are directly applicable to larger, more complex systems.

### Key Takeaways

1. **Automation is essential** for consistent, reliable deployments
2. **Observability must be built in**, not bolted on
3. **Security scanning** should be part of the pipeline, not manual
4. **Infrastructure as Code** (Kubernetes manifests) enables reproducible deployments
5. **Health checks** are critical for self-healing systems

### Future Work

To extend this project, I would:
- Add database integration with migrations
- Implement API authentication/authorization
- Set up Grafana dashboards for metrics visualization
- Add integration and end-to-end tests
- Deploy to a cloud provider (AWS EKS, GKE, or AKS)
- Implement GitOps with ArgoCD or Flux

---

**Repository:** https://github.com/ahmedmemnii/Devops  
**Docker Hub:** https://hub.docker.com/r/ahmedmemni/devops-rest-api

## 📋 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check endpoint |
| `/hello` | GET | Greeting endpoint (supports `?name=` query param) |
| `/metrics` | GET | Custom metrics (JSON format) |
| `/prometheus` | GET | Prometheus-compatible metrics |
| `/` | GET | Root endpoint with API info |

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- kubectl (for Kubernetes deployment)

### Local Development

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/devops-rest-api.git
cd devops-rest-api
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

The API will be available at `http://localhost:8000`

5. **Run tests**
```bash
pytest test_app.py -v
```

## 🐳 Docker Usage

### Build Docker Image

```bash
docker build -t devops-rest-api:latest .
```

### Run with Docker

```bash
docker run -d -p 8000:8000 --name devops-api devops-rest-api:latest
```

### Run with Docker Compose

```bash
docker-compose up -d
```

Access the API at `http://localhost:8000`

### Stop and remove

```bash
docker-compose down
```

## ☸️ Kubernetes Deployment

### Prerequisites
- Kubernetes cluster (minikube, kind, or cloud provider)
- kubectl configured

### Deploy to Kubernetes

1. **Apply ConfigMap**
```bash
kubectl apply -f k8s/configmap.yaml
```

2. **Deploy the application**
```bash
kubectl apply -f k8s/deployment.yaml
```

3. **Create the service**
```bash
kubectl apply -f k8s/service.yaml
```

4. **Verify deployment**
```bash
kubectl get pods
kubectl get services
```

5. **Access the API**

Using NodePort:
```bash
# Get the node IP
kubectl get nodes -o wide

# Access via NodePort (30080)
curl http://<NODE_IP>:30080/health
```

Using port-forward:
```bash
kubectl port-forward service/devops-rest-api-service 8000:80
curl http://localhost:8000/health
```

### Scale the deployment

```bash
kubectl scale deployment devops-rest-api --replicas=5
```

### Check logs

```bash
kubectl logs -l app=devops-rest-api --tail=100 -f
```

## 📊 API Examples

### Health Check
```bash
curl http://localhost:8000/health
```
Response:
```json
{
  "status": "healthy",
  "service": "devops-rest-api",
  "version": "1.0.0"
}
```

### Hello Endpoint
```bash
curl http://localhost:8000/hello?name=DevOps
```
Response:
```json
{
  "message": "Hello, DevOps!",
  "trace_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "timestamp": 1705334400.123
}
```

### Metrics
```bash
curl http://localhost:8000/metrics
```
Response:
```json
{
  "request_count": 42,
  "uptime_seconds": 3600.45,
  "status": "operational"
}
```

### Prometheus Metrics
```bash
curl http://localhost:8000/prometheus
```

## 🔐 Security Scanning

### SAST (Static Analysis)

Run Bandit for security scanning:
```bash
bandit -r app.py
```

### DAST (Dynamic Analysis)

The CI pipeline includes OWASP ZAP scanning against the running container.

## 🔄 CI/CD Pipeline

The GitHub Actions pipeline includes:

1. **Lint and Test**
   - Code linting with flake8
   - Unit tests with pytest
   - SAST scanning with Bandit

2. **Build Docker Image**
   - Multi-stage Docker build
   - Image caching for faster builds

3. **DAST Scan**
   - OWASP ZAP baseline scan
   - Runs against containerized application

4. **Security Scan**
   - Semgrep for additional security checks

### Workflow Trigger

The pipeline runs on:
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`

## 📦 Project Structure

```
devops-rest-api/
├── .github/
│   ├── workflows/
│   │   └── ci.yml                 # GitHub Actions CI pipeline
│   └── ISSUE_TEMPLATE/
│       └── feature_template.md    # Issue template
├── k8s/
│   ├── deployment.yaml            # Kubernetes deployment
│   ├── service.yaml               # Kubernetes service
│   └── configmap.yaml             # Kubernetes config
├── .zap/
│   └── rules.tsv                  # OWASP ZAP rules
├── app.py                         # Main FastAPI application (141 lines)
├── test_app.py                    # Unit tests
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Multi-stage Docker build
├── docker-compose.yml             # Docker Compose config
├── .dockerignore                  # Docker ignore file
├── .gitignore                     # Git ignore file
├── bandit.yaml                    # Bandit SAST config
└── README.md                      # This file
```

## 🎫 GitHub Issues & PR Strategy

### Creating Issues

Use the GitHub issue template to create feature requests or bug reports.

### Suggested Issues for this Project

1. **Issue #1: Initial Project Setup**
   - Create repository structure
   - Add .gitignore and basic configs

2. **Issue #2: Implement FastAPI Backend**
   - Create health, hello, and metrics endpoints
   - Add structured logging and tracing

3. **Issue #3: Add Unit Tests**
   - Write tests for all endpoints
   - Set up pytest configuration

4. **Issue #4: Create Docker Configuration**
   - Write multi-stage Dockerfile
   - Add docker-compose.yml

5. **Issue #5: Set Up CI Pipeline**
   - Configure GitHub Actions
   - Add linting and testing

6. **Issue #6: Add Security Scanning**
   - Integrate Bandit (SAST)
   - Add OWASP ZAP (DAST)

7. **Issue #7: Create Kubernetes Manifests**
   - Write deployment, service, and configmap
   - Test on local cluster

8. **Issue #8: Documentation**
   - Write comprehensive README
   - Add API documentation

### PR Strategy

**Recommended approach:**

1. **PR #1: Project Initialization**
   - Merges: Issue #1
   - Files: .gitignore, requirements.txt, bandit.yaml

2. **PR #2: Backend Implementation**
   - Merges: Issue #2
   - Files: app.py
   - Review focus: Code quality, endpoint design

3. **PR #3: Testing Suite**
   - Merges: Issue #3
   - Files: test_app.py
   - Review focus: Test coverage, edge cases

4. **PR #4: Containerization**
   - Merges: Issue #4
   - Files: Dockerfile, docker-compose.yml, .dockerignore
   - Review focus: Image size, security best practices

5. **PR #5: CI/CD Pipeline**
   - Merges: Issue #5, #6
   - Files: .github/workflows/ci.yml, .zap/rules.tsv
   - Review focus: Pipeline efficiency, security checks

6. **PR #6: Kubernetes Deployment**
   - Merges: Issue #7
   - Files: k8s/*.yaml
   - Review focus: Resource limits, security context

7. **PR #7: Documentation**
   - Merges: Issue #8
   - Files: README.md, ISSUE_TEMPLATE
   - Review focus: Clarity, completeness

## 🧪 Testing

### Run All Tests
```bash
pytest test_app.py -v
```

### Run with Coverage
```bash
pip install pytest-cov
pytest test_app.py --cov=app --cov-report=html
```

### Test Docker Build
```bash
docker build -t devops-rest-api:test . && docker run --rm -p 8000:8000 devops-rest-api:test
```

## 📈 Monitoring & Observability

### Structured Logging

All requests are logged in JSON format with:
- `trace_id`: Unique identifier per request
- `method`: HTTP method
- `path`: Request path
- `status_code`: Response status
- `duration_seconds`: Request processing time

### Prometheus Integration

The `/prometheus` endpoint exposes:
- `http_requests_total`: Total number of HTTP requests
- `http_request_duration_seconds`: Request duration histogram

Configure Prometheus to scrape:
```yaml
scrape_configs:
  - job_name: 'devops-api'
    static_configs:
      - targets: ['devops-rest-api-service:80']
```

## 🛠️ Development

### Code Style

This project follows:
- PEP 8 style guide
- Maximum line length: 120 characters
- Type hints where applicable

### Linting
```bash
flake8 app.py --max-line-length=120
```

## 📝 License

This project is for educational purposes as part of a DevOps class project.

## 🤝 Contributing

1. Create a new branch from `develop`
2. Make your changes
3. Write/update tests
4. Submit a PR with a clear description
5. Ensure all CI checks pass

## 📧 Contact

For questions or feedback, please open an issue in the repository.

---

**Built with ❤️ for DevOps learning**
