# Observability: Structured Logging & Request Tracing

## Structured JSON Logging
Implemented using `structlog` library:
- All logs in JSON format
- ISO 8601 timestamps
- Consistent field names
- Easy to parse by log aggregators

## Request Tracing
- **Unique trace_id** for every request (UUID4)
- trace_id added to response headers: `X-Trace-ID`
- trace_id included in all log entries
- Enables end-to-end request tracking

## Log Fields Captured
```json
{
  "event": "request_received",
  "trace_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "method": "GET",
  "path": "/hello",
  "client_ip": "172.24.0.1",
  "timestamp": "2026-01-15T14:41:24.605622Z"
}
```

## Response Logging
```json
{
  "event": "request_completed",
  "trace_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "method": "GET",
  "path": "/hello",
  "status_code": 200,
  "duration_seconds": 0.0009,
  "timestamp": "2026-01-15T14:41:24.606495Z"
}
```

## Implementation
- Middleware automatically logs all requests
- No code changes needed in endpoints
- Trace propagation through entire request lifecycle
- Compatible with distributed tracing systems

## Benefits
- Easy debugging with trace_id
- Performance monitoring via duration
- Security auditing with client_ip
- Machine-readable logs for analysis
