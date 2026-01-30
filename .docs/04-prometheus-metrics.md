# Prometheus Metrics Implementation

## Metrics Exposed

### 1. Request Counter
```
http_requests_total{method="GET", endpoint="/health", status="200"}
```
- **Type:** Counter
- **Labels:** method, endpoint, status
- **Purpose:** Track total number of requests per endpoint

### 2. Request Duration
```
http_request_duration_seconds{method="GET", endpoint="/health"}
```
- **Type:** Histogram
- **Labels:** method, endpoint
- **Purpose:** Track request response times
- **Buckets:** 0.005s to 10s

## Endpoints

### /prometheus
- **Format:** Prometheus exposition format
- **Usage:** Scraped by Prometheus server
- **Contains:** All metrics + Python runtime metrics

### /metrics (Custom)
- **Format:** JSON
- **Fields:**
  - `request_count`: Total requests served
  - `uptime_seconds`: Service uptime
  - `status`: Operational status

## Example Output

**Prometheus Format:**
```
# HELP http_requests_total Total HTTP requests
# TYPE http_requests_total counter
http_requests_total{endpoint="/health",method="GET",status="200"} 42.0

# HELP http_request_duration_seconds HTTP request duration
# TYPE http_request_duration_seconds histogram
http_request_duration_seconds_bucket{endpoint="/health",le="0.005",method="GET"} 40.0
http_request_duration_seconds_count{endpoint="/health",method="GET"} 42.0
http_request_duration_seconds_sum{endpoint="/health",method="GET"} 0.0863
```

**JSON Format:**
```json
{
  "request_count": 42,
  "uptime_seconds": 3600.45,
  "status": "operational"
}
```

## Integration
- Automatic metric collection via middleware
- No manual instrumentation needed per endpoint
- Compatible with Prometheus, Grafana, and other tools
- Low overhead performance impact

## Prometheus Configuration
```yaml
scrape_configs:
  - job_name: 'devops-api'
    static_configs:
      - targets: ['localhost:8000']
    metrics_path: '/prometheus'
```
