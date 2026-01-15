"""
Simple REST API for DevOps demonstration
Includes health check, greeting, metrics, logging, and tracing
"""
import time
import uuid
import logging
from contextlib import asynccontextmanager
from typing import Dict, Any

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import structlog

# Metrics
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration', ['method', 'endpoint'])

# Configure structured logging
structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ]
)
logger = structlog.get_logger()

# Application state
app_state = {"request_count": 0, "start_time": time.time()}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    logger.info("application_startup")
    yield
    logger.info("application_shutdown")


app = FastAPI(title="DevOps REST API", version="1.0.0", lifespan=lifespan)


@app.middleware("http")
async def add_tracing_and_logging(request: Request, call_next):
    """Add trace_id and structured logging to every request"""
    trace_id = str(uuid.uuid4())
    request.state.trace_id = trace_id
    
    start_time = time.time()
    
    # Log request
    logger.info(
        "request_received",
        trace_id=trace_id,
        method=request.method,
        path=request.url.path,
        client_ip=request.client.host if request.client else None
    )
    
    # Process request
    response = await call_next(request)
    
    # Calculate duration
    duration = time.time() - start_time
    
    # Update metrics
    app_state["request_count"] += 1
    REQUEST_COUNT.labels(method=request.method, endpoint=request.url.path, status=response.status_code).inc()
    REQUEST_DURATION.labels(method=request.method, endpoint=request.url.path).observe(duration)
    
    # Log response
    logger.info(
        "request_completed",
        trace_id=trace_id,
        method=request.method,
        path=request.url.path,
        status_code=response.status_code,
        duration_seconds=round(duration, 4)
    )
    
    # Add trace_id to response headers
    response.headers["X-Trace-ID"] = trace_id
    
    return response


@app.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "devops-rest-api",
        "version": "1.0.0"
    }


@app.get("/hello")
async def hello(request: Request, name: str = "DevOps") -> Dict[str, Any]:
    """Greeting endpoint"""
    trace_id = getattr(request.state, "trace_id", "unknown")
    return {
        "message": f"Hello, {name}!",
        "trace_id": trace_id,
        "timestamp": time.time()
    }


@app.get("/metrics")
async def metrics_endpoint() -> Dict[str, Any]:
    """Custom metrics endpoint (JSON format)"""
    uptime = time.time() - app_state["start_time"]
    return {
        "request_count": app_state["request_count"],
        "uptime_seconds": round(uptime, 2),
        "status": "operational"
    }


@app.get("/prometheus")
async def prometheus_metrics():
    """Prometheus metrics endpoint"""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.get("/")
async def root() -> Dict[str, Any]:
    """Root endpoint"""
    return {
        "service": "DevOps REST API",
        "version": "1.0.0",
        "endpoints": ["/health", "/hello", "/metrics", "/prometheus"]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
