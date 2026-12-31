# AGENTS.md — gemini-local-mcp

- Fork of `shino369/gemini-local-mcp` (`SanHsien/gemini-local-mcp` only — never push or open PRs to `upstream`).
- Never start Tailscale Funnel, register scheduled tasks, or install globally without explicit approval.
- Keep `tools/check_upstream_updates.py` and `tools/check_dependency_freshness.py` byte-for-byte identical to `repo-fleet-ops`.
- Every modified upstream-owned file must be registered in `docs/DIVERGENCE.md`.
- Run `pwsh -NoProfile -File tools/dev_check.ps1` and `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork` before committing.
