$ErrorActionPreference = "Stop"
Write-Host "==> Upstream typecheck, build, and tests"
pnpm check
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "==> Fork contract tests"
python -m unittest discover -s tests_fork -v
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "==> Maintenance links"
python tools/check_links.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "==> Divergence registry"
python tools/check_divergence.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "DEV CHECK PASSED"
