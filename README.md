# Cats vs Dogs — DevOps Kubernetes & CI/CD Project (2547144)

## Repository Structure
- `k8s/` — Kubernetes manifests (Deployment, Service, ConfigMap, Secret, Job, CronJob)
- `cats-vs-dogs-chart/` — Helm chart for packaging, deploying, and upgrading the application
- `app/` — Cats vs Dogs Flask web application, `Dockerfile`, and `pytest` unit tests
- `.github/workflows/ci-cd.yml` — Automated GitHub Actions CI/CD pipeline (Build → Test → Publish to GHCR → Deploy to Kubernetes & Verify)
