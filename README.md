# Cats vs Dogs — DevOps Kubernetes, CI/CD & Monitoring Project (2547144)

## Repository Structure
- `k8s/` — Task 1.a & 1.b Kubernetes manifests (Deployment, Service, ConfigMap, Secret, Job, CronJob)
- `cats-vs-dogs-chart/` — Task 1.b Helm chart for packaging, deploying, and upgrading the application
- `app/` — Task 2.a Cats vs Dogs Flask web application, `Dockerfile`, and `pytest` unit tests
- `.github/workflows/ci-cd.yml` — Task 2.a automated GitHub Actions CI/CD pipeline (Build → Test → Publish to GHCR → Deploy to Kubernetes & Verify)
- `monitoring/` — Task 2.b Prometheus (`prometheus.yml`), alert rules (`alert-rules.yml`), Alertmanager (`alertmanager.yml`), and full Kubernetes monitoring stack (`all-monitoring.yaml` with Blackbox Exporter, Node Exporter, Prometheus, Alertmanager, and Grafana)
