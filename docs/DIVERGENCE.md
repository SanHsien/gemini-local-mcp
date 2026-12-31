# Divergence Registry

Tracks every upstream-owned file modified since baseline `13062cd`.

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `README.md` | 上游中文說明頁 | 頂端加上 fork 維護與未全域安裝說明 | 明確標示本倉庫為獨立 fork 並導向 `FORK.md`/`REVIEW.md` | 同步上游後保留頂端 `<!-- sanhsien-fork-notice -->` 區塊 |
| `.gitattributes` | 上游換行設定 | 統一 `eol=lf`、Windows 腳本 `eol=crlf`、二進位標記 | 確保 Windows 11 原生執行 `.ps1`/`.bat`/`.cmd` 換行一致 | 若上游新增規則，保留本 fork 換行設定並合併新增項 |
| `.github/workflows/ci.yml` | 跨平台矩陣且使用浮動 tag | 收斂為 Windows-only（Node 22/24、Python 3.11），pin 40 字元 SHA，加入連結／分歧／契約測試 | 符合本機 Windows-only CI 與供應鏈 SHA 固定規範 | 若上游新增測試步驟，合併進本檔 Windows job 並維持 SHA pin |
| `.gitignore` | 未忽略 Python 快取與自動產生的檢視報告 | 加上 `__pycache__/`、`*.py[cod]`、`upstream-review-report.md`、`dependency-freshness-report.md` | 避免本地執行 fork 檢查腳本後把快取與暫存報告誤入版控 | 同步上游後保留此四行忽略規則 |
| `package.json` | `"zod": "^3.24.2"` | 升級至 `"zod": "^4.6.7"` | 修復 2 項 Dependabot high 告警（`zod` 驗證耗盡記憶體） | 上游升級至 Zod v4 後即可消除差異 |
| `pnpm-lock.yaml` | `hono@4.13.23`、`zod@3.25.76` | 更新為 `hono@4.13.28`、`zod@4.6.7` | 修復 3 項 Dependabot 告警（`hono` low + `zod` 2 high） | 隨上游依賴同步更新 |
| `src/config.ts` | 4 處 nested object 使用 Zod v3 `.default({})` | 改用 Zod v4 `.prefault({})` | 相容 Zod v4 嚴格型別檢查並維持既有預設行為 | 上游遷移至 Zod v4 後即可消除差異 |
