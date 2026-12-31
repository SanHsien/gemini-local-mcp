# REVIEW — gemini-local-mcp

本文件記錄 `SanHsien/gemini-local-mcp`（fork 自 `shino369/gemini-local-mcp`）的安全掃描、程式碼審查、已修復項目、本地與遠端驗證證據。

## 1. 基準與狀態

- 類型：上游 TypeScript／Node.js 本機 MCP Server fork（MIT License）
- 上游基準 SHA：`13062cd5abb8a796dc5d03ec0367559e71b2a4fd`（PR watermark `3`，Issue watermark `3`）
- 維護腳手架與依賴修復 commits：`6f677ba`（腳手架）、`884da73`（`hono`/`zod` 安全升級與 `.gitignore` 清理）
- 全域安裝與服務狀態：**未安裝**至全域環境，亦**未啟動**任何常駐 Tailscale Funnel 或背景排程。

## 2. 安全掃描結果

### 2.1 `verify_agent_skill_pack_safety.py --pack`

- 結果：exit `1`（`[FAIL]`；掃描 53 檔；`FAIL 10`、`REVIEW 6`、`UNSCANNED 0`）
- 逐項人工複核結論：**全數為防禦性黑名單、負向安全測試與威脅模型文件誤報，無惡意程式碼**：
  - `src/mcp/tools.ts:55`、`src/security/pathGuard.ts:22`：禁止讀取 `.netrc` 等憑證檔之防禦清單。
  - `src/security/permissions.ts:33`：攔截 `curl/iwr | sh/iex` 之正則黑名單。
  - `tests/oauth-and-mcp.test.ts:1038,1040`、`tests/security.test.ts:374,376,381,391,395`：驗證防禦規則是否正確攔截的負向測試字串。
  - `README.md`、`README.en.md`、`SECURITY.md`、`.git/hooks/pre-receive.sample:14`：風險說明文字與 Git 預設範例檔。

### 2.2 `SkillSpector`（`--no-llm --format json`）

- `issues`：`0` 筆，`max_issue_severity`：`NONE`，`execution_successful`：`true`
- 覆蓋率：`39 / 39`（`100.0%`，`partially_inspected_files: 0`，`entirely_uninspected_files: 0`）
- `analysis_completeness.status`：`partial`（本機 SkillSpector 虛擬環境缺少 `tree_sitter_javascript`、`tree_sitter_bash`、`semver` 等 analyzer 模組，計 26 項 `analyzer_load_error`）。
- `risk_assessment`：`score: 0`、`severity: LOW`、`recommendation: CAUTION`。

## 3. 審查發現與修復

| ID | 嚴重度 | 檔案 | 問題描述 | 處置與狀態 |
| --- | --- | --- | --- | --- |
| GLM-01 | High | `package.json`、`pnpm-lock.yaml`、`src/config.ts` | Dependabot 告警 3 筆：`zod`（2 high，驗證耗盡記憶體，patched `4.6.6`）、`hono`（1 low，patched `4.13.26`） | 升級 `zod` 至 `^4.6.7`、`hono` 至 `4.13.28`；將 `src/config.ts` 4 處 `.default({})` 改為 `.prefault({})` 相容 Zod v4；關閉已取代的 Dependabot PR #1 與 #2 並刪除分支（`884da73`，2026-12-31） |
| GLM-02 | Low | `.gitignore` | 初次推送誤將 `tools/__pycache__`、`tests_fork/__pycache__`、`upstream-review-report.md`、`dependency-freshness-report.md` 納入版控 | 已移除快取與暫存報告並補入 `.gitignore`，同步登錄於 `docs/DIVERGENCE.md`（`884da73`，2026-12-31） |
| GLM-03 | Info | `tools/upstream_baseline.json`、`docs/DIVERGENCE.md`、`.github/workflows/ci.yml` | 補齊 canonical `check_upstream_updates.py` 與 `check_dependency_freshness.py`、Windows-only CI（Node 22/24、Python 3.11、40 字元 SHA pin）、CodeQL、`upstream-check`、`dependency-freshness`（保留 `@types/node`、`typescript` 兩項 major deferral 至 `2027-01-31`） | 已完成並通過所有契約檢查（`6f677ba` / `884da73`，2026-12-31） |

## 4. 本地驗證結果（`884da73`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`DEV CHECK PASSED`（exit `0`）
  - `pnpm check`（`tsc --noEmit`、`tsc`、`vitest run`）：`Test Files 2 passed (2)`、`Tests 29 passed | 3 skipped (32)`（3.55s）。
  - Fork 契約測試：`Ran 3 tests in 0.153s`、`OK`；15 份維護文件 0 缺檔；7/7 分歧登錄一致。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork`：`All checks passed!`（exit `0`）。
- `python tools/check_dependency_freshness.py`：exit `0`（`zod` OK；`@types/node`、`typescript` DEFERRED；6 項 Actions SHA 全數 OK）。
- `python tools/check_upstream_updates.py --strict`：exit `0`。

## 5. 遠端 CI、安全告警與分支保護（`884da73`）

- `CI`（run `52979585623`）：`completed / success`（1m10s；Node 22 與 Node 24 Windows 矩陣通過）。
- `CodeQL`（run `52979586124`）：`completed / success`（1m17s；`javascript-typescript`、`python`、`actions` 通過）。
- `Dependency freshness`（run `52979691071`）：`completed / success`（15s）。
- `Upstream check`（run `52979166727`）：`completed / success`（12s）。
- `dependabot` open alerts：`0`（原 3 筆告警於 `884da73` 修復後歸零）。
- `code-scanning` open alerts：`0`（4 筆上游 CodeQL 警示經逐行覆核均屬誤判，已附程式碼證據於 GitHub 關閉）：
  - `#4` `src/oauth/crypto.ts:40`（`js/insufficient-password-hash`）：實為 HMAC-SHA256 簽署 OAuth owner cookie，非密碼雜湊。
  - `#3` `src/cli.ts:433`、`#2` `src/cli.ts:359`（`js/clear-text-logging`）：僅印出 `dataDir`、`profile`、`listenHost:listenPort`、`publicHost`、`allowDcr`，無任何憑證或 token。
  - `#1` `src/oauth/routes.ts:900`（`js/clear-text-storage-of-sensitive-data`）：`Set-Cookie` 僅存 HMAC-SHA256 簽章與到期時間（`HttpOnly; SameSite=Lax; Path=/oauth`）。
- 分支保護（`main`，`enforce_admins: false`）：已啟用 5 項必過 check contexts（`Build, test, and fork checks (windows-latest, Node 22)`、`Build, test, and fork checks (windows-latest, Node 24)`、`Analyze (javascript-typescript)`、`Analyze (python)`、`Analyze (actions)`）。

## 6. 殘留風險與限制

- 未來若決定啟用，必須僅以隨需 `scripts/session.ps1` 開啟、維持 `workspace` profile 與 `shell.enabled: false`，嚴禁將 `allowedRoots` 設為整個家目錄。
- `@types/node`（26.x）與 `typescript`（7.x）major 升級暫緩至 `2027-01-31` 或待上游遷移。
