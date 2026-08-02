from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_docker_compose_defines_optional_api_profile() -> None:
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")

    assert "api:" in compose
    assert "profiles:" in compose
    assert "pull_policy: build" in compose
    assert "LM_STUDIO_BASE_URL=${DOCKER_LM_STUDIO_BASE_URL:-http://host.docker.internal:1234/v1}" in compose
    assert "SEARXNG_BASE_URL=http://searxng:8080" in compose
    assert "condition: service_healthy" in compose
    assert "local-realtime-cache:" in compose


def test_dockerfile_runs_uvicorn_app() -> None:
    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")

    assert "python:3.12-slim" in dockerfile
    assert "uv sync --frozen --no-dev --extra mcp" in dockerfile
    assert "COPY scripts/mcp_server.py ./scripts/mcp_server.py" in dockerfile
    assert 'CMD ["/app/.venv/bin/uvicorn", "app.main:app"' in dockerfile


def test_glama_metadata_names_repository_maintainer() -> None:
    metadata = (ROOT / "glama.json").read_text(encoding="utf-8")

    assert '"$schema": "https://glama.ai/mcp/schemas/server.json"' in metadata
    assert '"MirLunaDEV"' in metadata


def test_windows_helper_can_start_api_profile() -> None:
    script = (ROOT / "scripts" / "start_search_backend.ps1").read_text(encoding="utf-8")

    assert "param(" in script
    assert "[switch]$Api" in script
    assert "docker compose --profile api up -d searxng api" in script
    assert "http://127.0.0.1:8787/health" in script


def test_mcp_wrapper_starts_backend_before_server() -> None:
    script = (ROOT / "scripts" / "start_mcp_with_backend.ps1").read_text(encoding="utf-8")

    assert "LOCAL_REALTIME_SEARCH_LOG_FILE" in script
    assert ".cache" in script
    assert "docker compose up -d searxng" in script
    assert "http://127.0.0.1:8080/search?q=health%20check&format=json" in script
    assert "scripts/mcp_server.py" in script


def test_one_click_launcher_starts_backend_and_preserves_model_choice() -> None:
    command = (ROOT / "START_LOCAL_SEARCH.cmd").read_text(encoding="utf-8")
    script = (ROOT / "scripts" / "start_local_realtime_search.ps1").read_text(encoding="utf-8")

    assert "-ExecutionPolicy Bypass" in command
    assert "scripts\\start_local_realtime_search.ps1" in command
    assert 'Join-Path $PSScriptRoot "start_search_backend.ps1"' in script
    assert 'Get-Process -Name "LM Studio"' in script
    assert "never changes it" in script
    assert "models/load" not in script


def test_searxng_uses_multiple_keyless_general_search_engines() -> None:
    settings = (ROOT / "docker" / "searxng" / "settings.yml").read_text(encoding="utf-8")

    assert "keep_only:" in settings
    for engine in ("bing", "mojeek", "mwmbl", "yep"):
        assert f"- {engine}" in settings
        assert f"- name: {engine}" in settings


def test_compose_ports_are_bound_to_localhost_only() -> None:
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")

    assert '"127.0.0.1:8080:8080"' in compose
    assert '"127.0.0.1:8787:8787"' in compose
    assert '- "8080:8080"' not in compose
    assert '- "8787:8787"' not in compose
