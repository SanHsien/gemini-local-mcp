# ROADMAP — gemini-local-mcp

## 現況

`2026-12-31` 自 `shino369/gemini-local-mcp`（`13062cd`，MIT）fork 建立，補齊 Windows-only CI（Node 22/24）、CodeQL、上游追蹤與依賴新鮮度檢查。**未安裝**至全域環境，亦未開啟常駐 Tailscale Funnel。

## 近期：可以直接動手

| 項目 | 說明 | 驗收方式 |
| --- | --- | --- |
| 追蹤上游與 npm 依賴 | 定期檢視 `upstream-check` 與 `dependency-freshness`（目前 5 項上游套件已設 deferral 至 2027-01-31） | 相關 workflow 皆 `success` 或依規更新 |
