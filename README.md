# AutoDeployGPT – AI CI/CD Workflow Generator

AutoDeployGPT is a minimal CLI that inspects a project directory and generates:
- Dockerfile
- GitHub Actions workflow
- Kubernetes deployment manifest

For simplicity this prototype assumes a Python web application.

Usage:
```bash
pip install -r requirements.txt
python -m app.main ./sample_project
```
