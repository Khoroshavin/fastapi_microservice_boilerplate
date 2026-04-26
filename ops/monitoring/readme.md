# Monitoring


## Tech stack
- **Prometheus**: For metrics collection and storage.
- **Grafana**: For visualization of metrics.
- **Promtail** For log collection and forwarding to Loki.
- **Loki**: For log aggregation.


## Access
- App metrics: http://0.0.0.0:8000/metrics
- **Grafana**: http://0.0.0.0:3001
  - username: `GF_SECURITY_ADMIN_USER` 
  - password: `GF_SECURITY_ADMIN_PASSWORD`
- **Prometheus**: http://0.0.0.0:9090/targets
- **Loki**: http://0.0.0.0:3100/services
- **Promtail**: http://0.0.0.0:9080

