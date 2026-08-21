# Flask + MySQL API — DevOps Playground

Author: Prayag Sangode

## Overview
This project provides a simple **Flask REST API** with a **MySQL backend**, containerized with Docker and deployable on Kubernetes.  
It is designed as a **complete DevOps playground** to test against:
- API Gateway
- Service Mesh (Istio/Linkerd)
- Nginx Ingress
- Observability stack: Prometheus, Alertmanager, Grafana, Loki, Alloy, Jaeger

## Project Structure
```
flask-mysql-api/
 ├── app.py                  # Flask API
 ├── requirements.txt        # Python dependencies
 ├── config.py               # MySQL config
 ├── db_init.sql             # Database schema
 ├── Dockerfile              # Container build
 └── k8s/                    # Kubernetes manifests
      ├── deployment.yaml
      ├── service.yaml
      ├── ingress.yaml
      ├── prometheus-servicemonitor.yaml
      ├── jaeger-tracing.yaml
```

## Quickstart

### 1. Local Run
```bash
docker run --name mysql -e MYSQL_ROOT_PASSWORD=root -p 3306:3306 -d mysql:8
docker exec -i mysql mysql -uroot -proot < flask-mysql-api/db_init.sql

docker build -t flask-mysql-api ./flask-mysql-api
docker run -p 5000:5000 --link mysql flask-mysql-api
```

### 2. Test Endpoints
```bash
curl http://localhost:5000/hello
curl -X POST http://localhost:5000/users -H "Content-Type: application/json" -d '{"name":"Prayag","email":"prayag@example.com"}'
curl http://localhost:5000/users
```

## Kubernetes Deployment
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
kubectl apply -f k8s/prometheus-servicemonitor.yaml
kubectl apply -f k8s/jaeger-tracing.yaml
```

Access via Ingress:
```
http://flask.local/hello
```

## Observability Integration
- **Prometheus** → Scrapes `/metrics` endpoint  
- **Alertmanager** → Alerts on latency/error thresholds  
- **Grafana** → Dashboards for API usage  
- **Loki** → Centralized logging from pods  
- **Jaeger** → Distributed tracing for requests  
- **Alloy** → Unified telemetry pipeline  

## Suggested Workflow
1. Build & push Docker image to registry  
2. Deploy manifests to Kubernetes  
3. Secure with Secrets & TLS  
4. Observe with Prometheus + Grafana  
5. Trace & log with Jaeger + Loki  
6. Scale with HPA  
7. Mesh with Istio/Linkerd  

## Next Steps
- Add **Helm chart** for packaging  
- Configure **Grafana dashboards**  
- Extend **CI/CD pipeline** for automated builds  
- Integrate with **API Gateway** for routing  
