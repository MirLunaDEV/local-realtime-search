import pytest

from app.search.base import SearchResult
from scripts.smoke_search import console_safe, run_smoke


class FakeProvider:
    def __init__(self, name: str, results: list[SearchResult] | None = None, error: Exception | None = None) -> None:
        self.name = name
        self.results = results or []
        self.error = error
        self.calls = 0

    async def search(self, query: str, *, limit: int) -> list[SearchResult]:
        self.calls += 1
        if self.error:
            raise self.error
        return self.results[:limit]


def test_console_safe_replaces_characters_unsupported_by_windows_codepage() -> None:
    assert console_safe("title — source", "cp949") == "title ? source"


@pytest.mark.anyio
async def test_smoke_search_uses_fallback_after_primary_failure() -> None:
    primary = FakeProvider("primary", error=RuntimeError("offline"))
    fallback = FakeProvider(
        "fallback",
        [SearchResult("Result", "https://example.com", "Evidence", "fallback", 1)],
    )

    assert await run_smoke("question", [primary, fallback]) == 0
    assert primary.calls == 1
    assert fallback.calls == 1


@pytest.mark.anyio
async def test_smoke_search_fails_when_all_providers_are_empty() -> None:
    primary = FakeProvider("primary")
    fallback = FakeProvider("fallback")

    assert await run_smoke("question", [primary, fallback]) == 1
