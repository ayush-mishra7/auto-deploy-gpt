from app.generators.dockerfile import generate_dockerfile
from app.generators.github_actions import generate_github_actions
from app.generators.kubernetes import generate_kubernetes

def test_dockerfile_non_empty():
    assert "FROM" in generate_dockerfile()

def test_ci_non_empty():
    assert "name: CI" in generate_github_actions()

def test_k8s_non_empty():
    assert "Deployment" in generate_kubernetes()
