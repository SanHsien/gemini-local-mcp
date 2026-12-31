# Decisions

## 2026-12-31 — Fork baseline and minimal divergence

- **Context**: `gemini-local-mcp` provides an OAuth 2.1 + PKCE local MCP server with Windows path/shell hardening.
- **Decision**: Maintain as an isolated fork on Windows-only CI; do not edit upstream `src/`, `package.json`, or `pnpm-lock.yaml`; track npm major/patch updates via `.github/dependency-deferrals.json`.
- **Consequence**: Upstream sync stays low-conflict; no global service or Tailscale Funnel is enabled.
