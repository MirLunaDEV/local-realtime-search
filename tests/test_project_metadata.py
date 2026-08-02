from pathlib import Path

import tomllib

from app.main import app


ROOT = Path(__file__).resolve().parents[1]


def test_application_version_matches_project_metadata() -> None:
    with (ROOT / "pyproject.toml").open("rb") as project_file:
        project = tomllib.load(project_file)

    assert app.version == project["project"]["version"]


def test_release_documents_reference_current_version() -> None:
    with (ROOT / "pyproject.toml").open("rb") as project_file:
        version = tomllib.load(project_file)["project"]["version"]

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{version}]" in changelog
