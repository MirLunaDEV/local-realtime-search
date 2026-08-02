from __future__ import annotations

import asyncio
import sys
from pathlib import Path
from typing import Protocol

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config import get_settings
from app.search.base import SearchResult
from app.search.duckduckgo import DuckDuckGoHtmlProvider
from app.search.searxng import SearxngProvider


class SearchProvider(Protocol):
    name: str

    async def search(self, query: str, *, limit: int) -> list[SearchResult]: ...


def console_safe(value: str, encoding: str | None = None) -> str:
    output_encoding = encoding or sys.stdout.encoding or "utf-8"
    return value.encode(output_encoding, errors="replace").decode(output_encoding)


async def run_smoke(query: str, providers: list[SearchProvider]) -> int:
    for provider in providers:
        try:
            results = await provider.search(query, limit=5)
        except Exception as exc:
            print(f"provider={provider.name} status=down error={exc}")
            continue

        status = "ok" if results else "empty"
        print(f"provider={provider.name} status={status} results={len(results)}")
        for result in results:
            print(console_safe(f"- {result.title[:90]} | {result.url}"))
        if results:
            return 0

    return 1


async def main() -> int:
    query = " ".join(sys.argv[1:]) or "LM Studio tool use docs"
    settings = get_settings()
    providers: list[SearchProvider] = [
        SearxngProvider(settings.searxng_base_url, timeout_seconds=settings.search_timeout_seconds),
        DuckDuckGoHtmlProvider(timeout_seconds=max(settings.search_timeout_seconds, 8)),
    ]
    return await run_smoke(query, providers)


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
