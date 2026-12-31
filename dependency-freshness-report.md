# Dependency freshness report

## npm packages (registry.npmjs.org)

| Package | Declared in | Requirement | Latest | Status |
| --- | --- | --- | --- | --- |
| `@modelcontextprotocol/sdk` | `package.json` | `@modelcontextprotocol/sdk@^1.25.0` | `1.32.3` | OK |
| `@types/node` | `package.json` | `@types/node@^24.19.2` | `26.6.12` | DEFERRED at 26.6.12: Upstream-owned devDependency (^24.19.2); major bump to 26.x not yet tested against upstream baseline. |
| `tsx` | `package.json` | `tsx@^4.19.3` | `4.23.18` | OK |
| `typescript` | `package.json` | `typescript@^5.8.3` | `7.1.2` | DEFERRED at 7.1.2: Upstream-owned devDependency (^5.8.3); major bump to 7.x is breaking and deferred until upstream migrates. |
| `vitest` | `package.json` | `vitest@^5.1.0` | `5.1.2` | OK |
| `zod` | `package.json` | `zod@^3.24.2` | `4.6.7` | DEFERRED at 4.6.7: Upstream-owned runtime dependency (^3.24.2); major bump to zod v4 is breaking and deferred until upstream migrates. |

## GitHub Actions (pinned in .github/workflows/)

| Package | Declared in | Requirement | Latest | Status |
| --- | --- | --- | --- | --- |
| `actions/checkout` | `ci.yml, codeql.yml, dependency-freshness.yml, upstream-check.yml` | `actions/checkout@v7.0.1` | `7.0.1` | OK |
| `actions/setup-node` | `ci.yml` | `actions/setup-node@v7.2.0` | `7.2.0` | OK |
| `actions/setup-python` | `ci.yml, dependency-freshness.yml, upstream-check.yml` | `actions/setup-python@v7.1.0` | `7.1.0` | OK |
| `github/codeql-action/analyze` | `codeql.yml` | `github/codeql-action/analyze@v4.39.7` | `4.39.7` | OK |
| `github/codeql-action/init` | `codeql.yml` | `github/codeql-action/init@v4.39.7` | `4.39.7` | OK |
| `pnpm/action-setup` | `ci.yml` | `pnpm/action-setup@v6.1.1` | `6.1.1` | OK |

Declared floors are compared with the current release at the precision each
declaration states. The installed environment is not inspected and no file is
edited by this check.

## Review policy

1. Read the release notes, then run the repository gate before raising anything.
2. Repin a GitHub Action by its new commit SHA with a `# vX.Y.Z` comment; do not
   switch a pinned SHA back to a floating tag.
3. Raising a floor only to silence this report is not an exit: a declaration is a
   compatibility promise. When the floor really must stay, record why:
   `# freshness-hold: <why>` on the declaring line for a standing policy, or an
   entry in `.github/dependency-deferrals.json` with `deferredLatest` for
   "reviewed, not now" (it expires once the registry passes that release).
