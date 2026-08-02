# Contributing

Thanks for helping local models research current information more reliably.

## Development Setup

```powershell
git clone https://github.com/MirLunaDEV/local-realtime-search.git
cd local-realtime-search
uv sync --extra dev --extra mcp
```

Run the quality checks before opening a pull request:

```powershell
uv run ruff check .
uv run pytest
```

For a live search smoke test, start SearXNG and run a focused benchmark:

```powershell
.\scripts\start_search_backend.ps1
uv run python scripts\benchmark.py --category direct_answer --category weather --out benchmark-results\smoke.json
```

## Pull Requests

- Keep changes focused and explain the user-visible behavior.
- Add or update tests for routing, provider, payload, or security changes.
- Preserve explicit LM Studio model selection; do not silently load or replace a model.
- Do not weaken private-network URL protections to make a test pass.
- Include provider health and citation behavior in regression coverage when changing search code.

Small fixes can go directly to a pull request. For broad behavior or new providers, open an issue first so the maintenance and privacy tradeoffs can be discussed.

## Reporting Problems

Use the GitHub issue templates for ordinary bugs and feature requests. Follow [`SECURITY.md`](SECURITY.md) for vulnerabilities or reports containing sensitive details.
