import pathlib
import typer
from app.generators.dockerfile import generate_dockerfile
from app.generators.github_actions import generate_github_actions
from app.generators.kubernetes import generate_kubernetes

app = typer.Typer()

@app.command()
def generate(path: str = "."):
    project = pathlib.Path(path).resolve()
    if not project.exists():
        raise typer.BadParameter("Path does not exist")
    output_dir = project / "autodeploy_output"
    output_dir.mkdir(exist_ok=True)
    (output_dir / "Dockerfile").write_text(generate_dockerfile(), encoding="utf-8")
    (output_dir / "ci.yml").write_text(generate_github_actions(), encoding="utf-8")
    (output_dir / "deployment.yaml").write_text(generate_kubernetes(), encoding="utf-8")
    typer.echo(f"Artifacts written to {output_dir}")

if __name__ == "__main__":
    app()
