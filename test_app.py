"""
Unit tests for the DevOps REST API
"""
import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "devops-rest-api"


def test_hello_default():
    """Test hello endpoint with default name"""
    response = client.get("/hello")
    assert response.status_code == 200
    data = response.json()
    assert "Hello, DevOps!" in data["message"]
    assert "trace_id" in data


def test_hello_with_name():
    """Test hello endpoint with custom name"""
    response = client.get("/hello?name=Alice")
    assert response.status_code == 200
    data = response.json()
    assert "Hello, Alice!" in data["message"]


def test_metrics():
    """Test metrics endpoint"""
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "request_count" in data
    assert "uptime_seconds" in data
    assert data["status"] == "operational"


def test_prometheus_metrics():
    """Test Prometheus metrics endpoint"""
    response = client.get("/prometheus")
    assert response.status_code == 200
    assert "http_requests_total" in response.text


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "DevOps REST API"
    assert "/health" in data["endpoints"]


def test_trace_id_in_headers():
    """Test that trace_id is added to response headers"""
    response = client.get("/health")
    assert "X-Trace-ID" in response.headers
    assert len(response.headers["X-Trace-ID"]) > 0
