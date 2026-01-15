# DevOps REST API - End-to-End DevOps Project

![CI Pipeline](https://github.com/yourusername/devops-rest-api/workflows/CI%20Pipeline/badge.svg)

A production-ready REST API demonstrating complete DevOps practices including CI/CD, security scanning, containerization, and Kubernetes deployment.

## 🎯 Project Overview

This project showcases a minimal yet production-grade REST API (under 150 lines) built with FastAPI, demonstrating:

- ✅ RESTful API design
- ✅ Structured JSON logging
- ✅ Distributed tracing (trace_id per request)
- ✅ Prometheus metrics
- ✅ GitHub Actions CI/CD pipeline
- ✅ SAST (Bandit) and DAST (OWASP ZAP) security scanning
- ✅ Multi-stage Docker builds
- ✅ Kubernetes deployment manifests
- ✅ Comprehensive unit tests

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
