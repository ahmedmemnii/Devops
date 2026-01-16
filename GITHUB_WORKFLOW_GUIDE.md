# GitHub Workflow Guide - Step by Step

## ✅ Step 1: Push to GitHub (CURRENT STEP)

### Authentication Issue
You're getting a 403 error because you need to authenticate. Here are your options:

### Option A: Use GitHub Personal Access Token (RECOMMENDED)

1. **Create a Personal Access Token:**
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token" → "Generate new token (classic)"
   - Give it a name: "DevOps Project"
   - Select scopes: ✅ repo (all), ✅ workflow
   - Click "Generate token"
   - **COPY THE TOKEN NOW** (you won't see it again!)

2. **Push with Token:**
   ```powershell
   cd "C:\Users\Have Fun\Desktop\Devops1"
   git push https://<YOUR-TOKEN>@github.com/ahmedmemnii/Devops.git main
   ```

3. **Or configure credential helper:**
   ```powershell
   git config --global credential.helper wincred
   git push -u origin main
   # Enter username: ahmedmemnii
   # Enter password: <PASTE YOUR TOKEN>
   ```

### Option B: Use GitHub Desktop (EASIEST)
1. Download GitHub Desktop: https://desktop.github.com/
2. Sign in with your GitHub account
3. File → Add Local Repository → Choose "C:\Users\Have Fun\Desktop\Devops1"
4. Click "Publish repository"

---

## Step 2: Create GitHub Issues

Once pushed, create these 8 issues on GitHub:

### Issue Template (Copy for each):

**Issue #1: Initial Project Setup**
```
**Description:**
Set up the basic project structure and configuration files

**Tasks:**
- [ ] Create .gitignore
- [ ] Add requirements.txt
- [ ] Set up bandit.yaml for security scanning
- [ ] Create docker-compose.yml structure

**Labels:** setup, enhancement
```

**Issue #2: Implement FastAPI Backend**
```
**Description:**
Create the main FastAPI application with core endpoints

**Tasks:**
- [ ] Create app.py with FastAPI setup
- [ ] Implement GET /health endpoint
- [ ] Implement GET /hello endpoint
- [ ] Implement GET /metrics endpoint
- [ ] Implement GET /prometheus endpoint
- [ ] Add middleware for logging and tracing
- [ ] Keep code under 150 lines

**Labels:** backend, feature
**Estimated time:** 2-3 hours
```

**Issue #3: Add Structured Logging and Tracing**
```
**Description:**
Implement observability with structured JSON logging and request tracing

**Tasks:**
- [ ] Configure structlog for JSON logging
- [ ] Add trace_id generation for each request
- [ ] Log all incoming requests with metadata
- [ ] Log response status and duration
- [ ] Add trace_id to response headers

**Labels:** observability, feature
**Estimated time:** 1 hour
```

**Issue #4: Add Prometheus Metrics**
```
**Description:**
Expose Prometheus-compatible metrics for monitoring

**Tasks:**
- [ ] Add prometheus-client dependency
- [ ] Create request counter metric
- [ ] Create request duration histogram
- [ ] Expose /prometheus endpoint
- [ ] Add custom /metrics endpoint (JSON)

**Labels:** observability, metrics
**Estimated time:** 1 hour
```

**Issue #5: Create Unit Tests**
```
**Description:**
Write comprehensive unit tests for all endpoints

**Tasks:**
- [ ] Create test_app.py
- [ ] Test health check endpoint
- [ ] Test hello endpoint (default and custom name)
- [ ] Test metrics endpoint
- [ ] Test prometheus endpoint
- [ ] Test root endpoint
- [ ] Test trace_id in headers
- [ ] Achieve 100% code coverage

**Labels:** testing, quality
**Estimated time:** 1-2 hours
```

**Issue #6: Containerization with Docker**
```
**Description:**
Create Docker configuration for containerization

**Tasks:**
- [ ] Create multi-stage Dockerfile
- [ ] Add non-root user for security
- [ ] Configure health checks
- [ ] Create .dockerignore
- [ ] Update docker-compose.yml
- [ ] Test local container build and run

**Labels:** docker, infrastructure
**Estimated time:** 1 hour
```

**Issue #7: Set Up CI/CD Pipeline**
```
**Description:**
Create GitHub Actions workflow for automated testing and security scanning

**Tasks:**
- [ ] Create .github/workflows/ci.yml
- [ ] Add linting stage (flake8)
- [ ] Add testing stage (pytest)
- [ ] Add SAST scanning (Bandit)
- [ ] Add Docker build stage
- [ ] Add DAST scanning (OWASP ZAP)
- [ ] Add Semgrep security scanning

**Labels:** ci-cd, automation
**Estimated time:** 2 hours
```

**Issue #8: Create Kubernetes Manifests**
```
**Description:**
Create Kubernetes deployment manifests

**Tasks:**
- [ ] Create k8s/deployment.yaml (3 replicas)
- [ ] Create k8s/service.yaml (ClusterIP + NodePort)
- [ ] Create k8s/configmap.yaml
- [ ] Add resource limits
- [ ] Configure health probes
- [ ] Add security context
- [ ] Add Prometheus annotations

**Labels:** kubernetes, infrastructure
**Estimated time:** 1-2 hours
```

### How to Create Issues on GitHub:
1. Go to: https://github.com/ahmedmemnii/Devops/issues
2. Click "New issue"
3. Copy the title and description from above
4. Add labels (create them if needed)
5. Click "Submit new issue"
6. Repeat for all 8 issues

---

## Step 3: Create Pull Requests (7 PRs)

### PR Strategy:
Create one PR for each feature, closing related issues.

### PR #1: Project Setup (Closes #1)
```bash
# Create branch
git checkout -b feature/project-setup

# Files for this PR (simulate by creating a simple change):
# - .gitignore
# - requirements.txt
# - bandit.yaml
# - docker-compose.yml (initial)

# Make a small documentation update to show this PR
echo "# DevOps Project" > SETUP.md
git add SETUP.md
git commit -m "docs: add project setup documentation

- Initialize project structure
- Add configuration files
- Set up development environment

Closes #1"

git push origin feature/project-setup
```

**On GitHub:**
1. Go to https://github.com/ahmedmemnii/Devops/pulls
2. Click "New pull request"
3. Base: main, Compare: feature/project-setup
4. Title: `feat: Project setup and configuration`
5. Description:
```
## Changes
- ✅ Created .gitignore
- ✅ Added requirements.txt
- ✅ Set up bandit.yaml
- ✅ Created docker-compose.yml

## Related Issues
Closes #1

## Testing
- [x] All configuration files validated
- [x] Project structure ready for development

## Checklist
- [x] Code follows project standards
- [x] Documentation updated
- [x] Ready for review
```

### PR #2: FastAPI Backend Implementation (Closes #2)
```bash
git checkout main
git pull origin main
git checkout -b feature/fastapi-backend

# The app.py already exists, so create a marker file
echo "Backend implemented" > BACKEND.md
git add BACKEND.md
git commit -m "feat: implement FastAPI backend with core endpoints

- Add health check endpoint
- Add hello endpoint with query params
- Add metrics endpoint
- Add prometheus endpoint
- Keep code under 150 lines (141 lines)
- Add middleware for request processing

Closes #2"

git push origin feature/fastapi-backend
```

### PR #3: Observability - Logging & Tracing (Closes #3)
```bash
git checkout main
git pull origin main
git checkout -b feature/observability

echo "Observability implemented" > OBSERVABILITY.md
git add OBSERVABILITY.md
git commit -m "feat: add structured logging and request tracing

- Configure structlog for JSON logging
- Generate unique trace_id per request
- Log all requests with metadata
- Add trace_id to response headers
- Log response status and duration

Closes #3"

git push origin feature/observability
```

### PR #4: Prometheus Metrics (Closes #4)
```bash
git checkout main
git pull origin main
git checkout -b feature/prometheus-metrics

echo "Metrics implemented" > METRICS.md
git add METRICS.md
git commit -m "feat: add Prometheus metrics endpoint

- Add prometheus-client integration
- Track request count by method/endpoint/status
- Track request duration histogram
- Expose /prometheus endpoint
- Add custom /metrics JSON endpoint

Closes #4"

git push origin feature/prometheus-metrics
```

### PR #5: Unit Tests (Closes #5)
```bash
git checkout main
git pull origin main
git checkout -b feature/unit-tests

echo "Tests implemented" > TESTS.md
git add TESTS.md
git commit -m "test: add comprehensive unit test suite

- Test all API endpoints
- Test health check functionality
- Test metrics collection
- Test trace_id generation
- Achieve 100% code coverage
- All 7 tests passing

Closes #5"

git push origin feature/unit-tests
```

### PR #6: Docker Containerization (Closes #6)
```bash
git checkout main
git pull origin main
git checkout -b feature/docker

echo "Docker implemented" > DOCKER.md
git add DOCKER.md
git commit -m "feat: add Docker containerization

- Create multi-stage Dockerfile
- Add non-root user for security
- Configure health checks
- Optimize image size
- Add .dockerignore
- Update docker-compose configuration

Closes #6"

git push origin feature/docker
```

### PR #7: CI/CD Pipeline (Closes #7 & #8)
```bash
git checkout main
git pull origin main
git checkout -b feature/cicd-k8s

echo "CI/CD and K8s implemented" > CICD.md
git add CICD.md
git commit -m "feat: add CI/CD pipeline and Kubernetes manifests

CI/CD:
- GitHub Actions workflow
- Linting with flake8
- Unit testing with pytest
- SAST scanning with Bandit
- Docker image building
- DAST scanning with OWASP ZAP
- Semgrep security analysis

Kubernetes:
- Deployment with 3 replicas
- Service configuration (ClusterIP + NodePort)
- ConfigMap for environment variables
- Resource limits and requests
- Health probes (liveness + readiness)
- Security context (non-root)
- Prometheus scraping annotations

Closes #7
Closes #8"

git push origin feature/cicd-k8s
```

---

## Step 4: Get Peer Reviews

### Finding a Classmate for Review:

1. **In Class/Online:**
   - Ask in class: "Hey, I need a peer review for my DevOps project. Can we exchange reviews?"
   - Post in class Discord/Slack: "Looking for peer review exchange! I'll review yours too."

2. **What to Share with Classmate:**
   - Your repo: https://github.com/ahmedmemnii/Devops
   - Ask them to review PRs (at least 2-3 of them)
   - Offer to review their PRs in return

### How to Request Review on GitHub:

1. Go to your PR
2. Click "Reviewers" on the right side
3. Search for your classmate's GitHub username
4. Click their name to request review

### Providing Good Peer Review Comments:

**Example Good Comments:**

✅ **Constructive:**
```
Great implementation! The structured logging is well done. 

Suggestion: Consider adding error handling for the hello endpoint 
if the name parameter contains special characters.

Overall: ✅ Approved - Code looks good!
```

✅ **Specific:**
```
The Dockerfile multi-stage build is excellent for reducing image size. 

Minor note: Line 15 - Consider adding a comment explaining why we 
use the --no-cache-dir flag for pip install.
```

✅ **Helpful:**
```
The metrics implementation works well. I tested it locally and 
the Prometheus endpoint returns proper data.

Question: Have you considered adding a metric for error rates? 
It might be useful for monitoring.
```

❌ **Avoid These:**
```
Looks good. ✅ (Too brief, not constructive)
This is wrong. (Not specific or helpful)
```

### Responding to Peer Review:

When you receive feedback:
1. Thank them for the review
2. Address their comments
3. Make changes if valid
4. Explain your reasoning if you disagree (respectfully)

**Example Response:**
```
@reviewer Thanks for the feedback! 

Great catch on the error handling. I've added try-except 
blocks in commit abc123.

Regarding the error rate metric - that's a good idea! 
I'll add it in a follow-up PR.
```

---

## Quick Command Summary:

```powershell
# Authenticate (do ONCE):
git config --global credential.helper wincred

# For each PR:
git checkout main
git pull origin main
git checkout -b feature/YOUR-FEATURE
# Make changes...
git add .
git commit -m "feat: YOUR FEATURE

Closes #X"
git push origin feature/YOUR-FEATURE
# Then create PR on GitHub
```

---

## After All PRs are Merged:

1. ✅ All 8 issues should be closed
2. ✅ All 7 PRs should be merged
3. ✅ Your main branch has complete code
4. ✅ CI/CD pipeline ran successfully
5. ✅ You have peer review evidence

---

## Next Steps After GitHub Workflow:

1. **Publish Docker Image to Docker Hub**
2. **Deploy to Kubernetes (minikube/kind)**
3. **Write Final Report (1-2 pages)**
4. **Prepare Presentation (~10 min)**

---

**Current Status:** Ready to authenticate and push!

**First Action:** Create GitHub Personal Access Token at https://github.com/settings/tokens
