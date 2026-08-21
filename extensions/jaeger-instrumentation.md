## 🗂 Extended Repo Structure

```
flask-mysql-api/
 ├── app.py
 ├── requirements.txt
 ├── config.py
 ├── db_init.sql
 ├── Dockerfile
 ├── docker-compose.yaml
 ├── monitoring/
 │    ├── prometheus.yml
 │    ├── alertmanager.yml
 │    ├── alloy-config.yaml
 │    └── loki-local-config.yaml
 └── extensions/
      ├── api-gateway.yaml
      ├── service-mesh.yaml
      ├── nginx-ingress.yaml
      ├── grafana-dashboard.json
      └── jaeger-instrumentation.md
```

## Extension Configs

### `extensions/api-gateway.yaml`
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: api-gateway-config
data:
  routes: |
    - path: /hello
      service: flask-mysql-api
      port: 80
    - path: /users
      service: flask-mysql-api
      port: 80
```

### `extensions/service-mesh.yaml`
```yaml
apiVersion: networking.istio.io/v1alpha3
kind: VirtualService
metadata:
  name: flask-mysql-api
spec:
  hosts:
  - flask-mysql-api
  http:
  - route:
    - destination:
        host: flask-mysql-api
        port:
          number: 80
    retries:
      attempts: 3
      perTryTimeout: 2s
```

### `extensions/nginx-ingress.yaml`
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: flask-api-ingress
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  rules:
  - host: flask.local
    http:
      paths:
      - path: /hello
        pathType: Prefix
        backend:
          service:
            name: flask-mysql-api
            port:
              number: 80
      - path: /users
        pathType: Prefix
        backend:
          service:
            name: flask-mysql-api
            port:
              number: 80
```

### `extensions/grafana-dashboard.json`
```json
{
  "dashboard": {
    "title": "Flask API Metrics",
    "panels": [
      {
        "type": "graph",
        "title": "Requests per Second",
        "targets": [
          { "expr": "rate(flask_http_request_total[1m])" }
        ]
      },
      {
        "type": "graph",
        "title": "Error Rate",
        "targets": [
          { "expr": "rate(flask_http_request_total{status=~\"5..\"}[1m])" }
        ]
      },
      {
        "type": "graph",
        "title": "Latency (ms)",
        "targets": [
          { "expr": "histogram_quantile(0.95, sum(rate(flask_http_request_duration_seconds_bucket[5m])) by (le)) * 1000" }
        ]
      }
    ]
  }
}
```

### `extensions/jaeger-instrumentation.md`
```markdown
# Jaeger Instrumentation for Flask API

1. Install `opentelemetry` packages:
   ```
   pip install opentelemetry-api opentelemetry-sdk opentelemetry-instrumentation-flask opentelemetry-exporter-jaeger
   ```

2. Add tracing to `app.py`:
   ```python
   from opentelemetry import trace
   from opentelemetry.sdk.trace import TracerProvider
   from opentelemetry.sdk.trace.export import BatchSpanProcessor
   from opentelemetry.exporter.jaeger.thrift import JaegerExporter

   trace.set_tracer_provider(TracerProvider())
   jaeger_exporter = JaegerExporter(agent_host_name="jaeger", agent_port=6831)
   trace.get_tracer_provider().add_span_processor(BatchSpanProcessor(jaeger_exporter))
   ```

3. Restart the API and view traces in Jaeger UI (`http://localhost:16686`).
```

---

## 🔗 Integration Checklist

- API Gateway → Routes `/hello` and `/users`.  
- Service Mesh → Istio VirtualService with retries.  
- Nginx Ingress → Expose API with host rules.  
- Prometheus → Scrape `/metrics`.  
- Alertmanager → Email/Slack alerts.  
- Grafana → Dashboard JSON ready.  
- Loki → Collect logs.  
- Alloy → Unified telemetry pipeline.  
- Jaeger → Distributed tracing with OpenTelemetry.  
