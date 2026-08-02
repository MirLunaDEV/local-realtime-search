# 60-Second Demo

This demo proves the complete local workflow without requiring a paid search API or cloud model.

## Before Recording

1. Load the local model you want in LM Studio.
2. Double-click `START_LOCAL_SEARCH.cmd`.
3. In LM Studio, verify that the `local-realtime-search` MCP server is enabled.
4. Keep Docker Desktop's `local-realtime-searxng` container visible for the final shot.

## Recording Script

### 0-10 seconds

Show LM Studio with the chosen local model loaded. Briefly show the MCP tool list containing `local_research`, `local_status`, and `local_recover`.

### 10-40 seconds

Ask:

```text
Use local_research to answer: What changed recently in LM Studio MCP support? Include sources.
```

Show the research progress state, then the answer with clickable source URLs and citation IDs.

### 40-60 seconds

Show Docker Desktop with the local SearXNG container running. End on the answer and its source list.

## Verification

The backend should return at least one live result:

```powershell
Invoke-RestMethod "http://127.0.0.1:8080/search?q=LM%20Studio%20MCP&format=json" |
  Select-Object -ExpandProperty results |
  Select-Object -First 3 title,url,engine
```

The repository checks should pass:

```powershell
uv run ruff check .
uv run pytest
```

Do not edit source counts into the recording. Search results change over time, and the live provider health shown by the tool is the evidence.
