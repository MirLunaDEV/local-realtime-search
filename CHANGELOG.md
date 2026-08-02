# Changelog

All notable changes to this project are documented here.

## [0.2.0] - 2026-08-02

### Added

- Adaptive `auto` research mode with visible routing metadata.
- `deepsearch` mode for larger evidence and citation budgets.
- `local_status` MCP diagnostics and `local_recover` backend recovery.
- Windows one-click launcher for Docker Desktop, SearXNG, and LM Studio.
- Benchmark quality gates for citations, domains, evidence terms, strategies, and selected modes.
- Multi-OS CI coverage for Windows and Linux.

### Changed

- SearXNG now uses a resilient set of keyless general-search engines instead of relying on engines that repeatedly returned CAPTCHA responses.
- MCP payloads distinguish successful evidence collection from individual provider degradation.
- The loaded LM Studio model remains an explicit user choice and is never silently replaced.
- Docker publishes the API and SearXNG ports on localhost only.

### Fixed

- Prevented API-only `LM_STUDIO_MODEL` warnings from being presented as MCP search failures.
- Prevented repeated MCP research loops for near-duplicate tool calls.
- Improved handling of reasoning models that return empty final content.
- Normalized Korean prompts and direct answers across routing and regression tests.

## 0.1.0 - 2026-06-01

- Initial public development of the LM Studio realtime search MCP, API, browser UI, SearXNG backend, citations, and local cache.

[0.2.0]: https://github.com/MirLunaDEV/local-realtime-search/releases/tag/v0.2.0
