---
name: reference-management
description: Save, inspect, format, and verify scholarly references while preserving PubMed-first metadata trust boundaries.
---

# Reference Management Skill

觸發：存這篇、save、儲存文獻、列出 references、citation、格式化、PDF、foam、wikilink

## 🔒 核心規則：MCP-to-MCP 優先

| 方法                       | 資料來源               | 使用時機                 |
| -------------------------- | ---------------------- | ------------------------ |
| `save_reference_mcp(pmid)` | pubmed-search API 直取 | **永遠優先**             |
| `save_reference(article)`  | Agent 傳遞 metadata    | 僅 API 不可用時 fallback |

信任層：🔒 VERIFIED（PubMed 原始）→ 🤖 AGENT（`agent_notes`）→ ✏️ USER（人類筆記，AI 不碰）

---

## Zotero 交接

先用 `get_item` 讀取完整書目，確認 key、server_id、version 與 extra 中的 PMID。優先使用 `save_reference_mcp` 核對 PMID。需要保留收藏定位或直接來源不可用時，將 Keeper 的完整 get_item 結果交給 `reference_action(action="save_agent", article=...)`。定位與 Agent 提供的資料均為未驗證，不能以 PMID 或 DOI 自行宣稱已核對。

若提示身分衝突、撤稿、更正、不同收藏版本或需要重寫手動編修的筆記，停止自動合併。向作者列出來源、版本與差異，保留現有檔案。不要以刪除重建、改寫人類筆記或省略識別碼來繞過。

## 全文換版與重審

1. 用 `reference_action(action="analysis_get", pmid=...)` 讀取 Source revision。先確認同篇文獻及研究者同意換版。
2. 用 `reference_action(action="import_local", paths=..., metadata_json=...)`。JSON 包含 `replace_reference_id`、`expected_source_revision_sha256`、新 `asset_aware_doc_id`、`fulltext_sections` 和 `extracted_markdown`。如有 manifest、blocks、segmentation，原樣傳入對應的 asset_aware 欄位。不要重用舊定位或重寫手動修改的筆記。
3. 新版本生效後，根據回傳的草稿行號重查引用及圖表。再次作 analysis_get，逐項審查新版。使用 `reference_action(action="analysis_save", expected_source_revision_sha256=..., ...)` 提交新版分析。遇到衝突請重讀，不可只替換雜湊重送舊分析。

## MCP Tools

| 工具                      | 用途                        | 關鍵參數                                   |
| ------------------------- | --------------------------- | ------------------------------------------ |
| `save_reference_mcp` ⭐   | 用 PMID 儲存（推薦）        | `pmid`, `agent_notes?`, `project?`         |
| `save_reference`          | API 不可用時備援            | `article` (dict), `agent_notes?`           |
| `list_saved_references`   | 列出所有已儲存文獻          | `project?`                                 |
| `search_local_references` | 在已存文獻中搜尋            | `query`                                    |
| `get_reference_details`   | 取得單篇完整資訊+格式化引用 | `pmid`                                     |
| `check_reference_exists`  | 檢查是否已儲存              | `pmid`                                     |
| `read_reference_fulltext` | 讀取已下載 PDF              | `pmid`, `max_chars?` (預設 10000)          |
| `format_references`       | 格式化引用清單              | `pmids` (逗號分隔), `style?`, `journal?`   |
| `set_citation_style`      | 設定預設引用格式            | `style` (vancouver/apa/harvard/nature/ama) |
| `rebuild_foam_aliases`    | 重建 Foam wikilink 檔案     | `project?`                                 |

---

## 標準工作流

1. `pubmed-search` 搜尋文獻
2. 用戶選擇要儲存的文獻
3. `save_reference_mcp(pmid="...")` → 成功則完成
4. 失敗 → 改用 `save_reference(article={...})`

## agent_notes 指南

好：`"Key SR on remimazolam safety. Covers: CV stability, respiratory effects. Limitation: only ICU."`
壞：`"重要文獻"` ← 太模糊。應包含：關聯性、關鍵發現、方法學優缺、可引用數據。

---

## 相關技能

| Skill               | 關係                      |
| ------------------- | ------------------------- |
| literature-review   | 搜尋後呼叫本技能儲存      |
| draft-writing       | 寫草稿時引用已儲存文獻    |
| concept-development | 驗證 novelty 時需文獻支持 |
