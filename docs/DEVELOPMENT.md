# Development

## Requirements

- Windows 11 native, Node.js `>=22.12.0`, `pnpm` 12.x, Python 3.11+

## Checks

```powershell
pnpm install --frozen-lockfile
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork
```
