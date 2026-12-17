# 相依、內附副本與資料模型

適用於 mdpaper Phase A。其他產品可獨立採用，跨產品交換仍需研究者選擇。參見[兩條主線](research-ecosystem.md)與[版本計畫](https://github.com/u9401066/med-paper-assistant/blob/master/ROADMAP.md)。

## 變更前先回答三個問題

1. **誰有權修正這個事實？** 由該端維護原生模型、識別與版本。消費端保存引用、必要快照和自己的決策。更新上游資料不能覆寫研究者的註解或原有審查。
2. **拿掉這個服務，什麼成果會受影響？** 依具體任務選擇內建能力、合規宿主、外部介面或研究者交付的既有檔案。缺少必要的驗證就停止該項，其他工作可繼續。
3. **第二個消費者真的需要相同資料嗎？** 先尋找已有欄位、標準識別碼、工具與轉換器。跨語言時共享機器可讀規格、樣例與行為測試。只有同一規則有多個維護者、無法用規格消除差異且能獨立發版時才評估抽共用套件。

## 十個 repo 的實際依賴

下表記錄本輪工作區快照。範圍限於研究工具之間的整合與發行副本。短碼用於辨識歷史版本。安裝由各自鎖檔控制，禁止從本表解析依賴。

| 消費端與來源 | 現況 | 維護與失效處理 |
| --- | --- | --- |
| med-paper-assistant → pubmed-search-mcp | Git 子模組 `d8ddc6a`，旁邊的開發版 `4c61c3d`。另有 uv 的 pubmed 選配與十份上游技能副本 | 搜尋、原始 metadata 與已驗證儲存需分開測。服務不可用時保留未核對狀態 |
| med-paper-assistant → creativity-generation-unit | 子模組 `bb32a8f`，開發版 `80a670f`。creativity 是 uv 選配 | 由宿主處理 work order。停用後可人工或單 Agent 發想，不能當實證 |
| med-paper-assistant → asset-aware-mcp | 子模組 `fa0e348`，開發版 `be3187c` | 解析全文或附件時使用。已有合規全文定位可沿用，缺全文時標記證據限制 |
| med-paper-assistant → next-ai-draw-io | 子模組及開發版皆為 `9bde25b`，Python 套件位於 mcp-server | 保留歷史圖與模板。編輯器、實際渲染和圖像驗收分開測 |
| med-paper-assistant → zotero-keeper → PubMed | Zotero 用 `68a9a1a` 的 mcp-server 封存包。該版 Git 樹的 external/pubmed-search-mcp 指向 `8247af2`。開發版 `ea9b90e` 指向 `5842d22` | GitHub 原始碼封存包不含巢狀子模組內容。Zotero 的 pubmed extra 另宣告 `pubmed-search-mcp>=0.7.7`。需查實際載入來源及匯入結果，不能把三個 Git 指標當成同一安裝 |
| research-workbench → research-data-explorer | 平台 `be1475e` 以 RdeSession 啟動 RDE `8db492f`，另內附分析目錄快照。RDE 自己可透過 MCP 交付報告 | 用 RDE_REPO 與 RDE_PYTHON 指定引擎。平台工作區、權限、帳本和執行器留在平台。兩者都無需 mdpaper |
| research-data-explorer → automl-stat-mcp | vendor/automl-stat-mcp 是子模組 `caece16`，本次未初始化 | 重型引擎為選配。僅在方法適用時使用 local-lite，記錄實際引擎與限制。缺能力時不得擅換分析方法 |
| mdpaper 的宿主可選 academic-figures-mcp | `0b86c13` 鎖 MCP SDK 1.27.0，未列入 mdpaper 受管清單 | 允許且符合期刊政策時優先沿用宿主生成示意圖。專用工具獨立隔離測試，通過 SDK 2 及產物驗收後才考慮納管 |
| draw-with-you 與 next-ai-draw-io | `7b830c7` 有設計沿革、協定、VS Code 會話與讀取路徑。沒有可獨立掛載的 MCP 端點 | 保留授權及 NOTICE。先驗收獨立啟動、過期操作拒絕、人工編輯保留、可編輯來源與渲染圖，再切換和保留回退 |

[mdpaper 鎖檔](https://github.com/u9401066/med-paper-assistant/blob/master/mcp-integration-lock.json)另列唯讀 Node 工具 Foam。Python 的開發 extra、MCP 子程序、VSIX 發行檔與宿主內建工具各有不同的依賴來源。mdpaper 的 uv.lock 目前使用 MCP 2.1.1，RDE 要求 2.2 以上且低於 3，本次實跑 2.3.0。分開環境，逐對驗協定與代表操作。鎖定原始碼 commit 不代表鎖定整棵遞移套件樹。

### Vendor 的更新規則

| 類型 | 唯一修改端 | 驗收方式 |
| --- | --- | --- |
| Git 子模組 | 在上游修改，下游審查後同時更新 gitlink、整合鎖檔和受影響的啟動設定 | 核對 .gitmodules URL、Git 索引、checkout、pyproject、封存來源、入口與工具面。開發 HEAD 有差異不自動更新 |
| 技能與發行副本 | PubMed 上游技能 → mdpaper .claude/skills → Agent Plugin 與 VSIX。mdpaper 的自有技能直接從 .claude/skills 開始 | `python scripts/sync_companion_skills.py --check`、`python scripts/build_agent_plugin.py --check`、`node vscode-extension/scripts/bundle-assets.cjs check`。Python 內容由 sync-python 重建。禁止直接修下游副本 |
| 目錄與協定快照 | RDE 擁有 analysis_catalog.json，Workbench 的 shared/rde-analysis-catalog.json 為同步副本 | Workbench 執行 `node --import tsx scripts/sync-analysis-catalog.ts --check`。升版時檢閱差異，再用同腳本同步。另測執行器支援的方法 |
| 新引入的內附檔 | 先記來源、授權與 NOTICE、不可變版本或摘要、同步指令、用途與回退版本 | 可從來源重建、差異可核對，不混入開發者未提交內容。發行包缺檔要在乾淨環境重現 |

## 誰擁有資料模型

同一筆研究在不同產品有不同的工作狀態。採用三層邊界。產品保留原生模型，工具呼叫使用提供端協定，跨產品分享才輸出最小快照。不得引入共用 ORM、共用專案目錄或把所有 MCP 改成同一張表。

| 事實 | 優先重用 | 交接時保留什麼 |
| --- | --- | --- |
| 出版品、收藏及引文 | PubMed 的 UnifiedArticle / ArticleIdentifier、Zotero 的庫與項目鍵、mdpaper 的 [ReferenceConverter](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/domain/services/reference_converter.py) 與 Reference | 原始 PMID、DOI、來源及版本。格式化字串僅供顯示。文獻去重與同一研究的多篇報告分開裁決 |
| 全文與圖表定位 | Asset-Aware 的 DocId、AssetRef，mdpaper 的 SourcePassage | 來源版本、頁段或表格位置及證據層級。重新解析後核對定位，保留人類註解 |
| 資料集、執行與檔案 | RDE 的 RdeResult、ResultContext、SourceReference、ArtifactReference。Workbench 在 shared/rde.ts 驗證 rde-result-v1 | 呼叫取 structuredContent，檢查工具、狀態、project_id、dataset_id、artifact_id、長度與摘要。原生 revision 是字串摘要，不能填到交換層的正整數 revision |
| 研究承諾與稿件 | mdpaper 的 [OutcomePlan、ManuscriptClaim](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/domain/value_objects/manuscript_claim.py) | claim_id、證據與段落由 mdpaper 持有。另建映射連到分析結果。研究問題、估計值、文字主張和圖稿各自有識別，不互換 |
| 跨產品引用 | [ResearchExchange](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/domain/value_objects/research_exchange.py) 產出 [v1 Schema](https://github.com/u9401066/med-paper-assistant/blob/master/schemas/research/exchange-v1.schema.json) | 只投影 project、evidence、analysis、artifact、review、decision。保留原生收據，拒收無法判定的映射。此快照沒有匯入、背書或投稿權 |

### A3b 文獻交接與拒收

以 `save_reference_mcp(pmid)` 從 PubMed 取回已驗證資料。Zotero Keeper 的 `get_item` 外層與 item 都可傳給 `reference_action(action="save_agent")`。此路徑只能提供未驗證的書目或收藏定位。即使 extra 中有 PMID，信任等級仍是 agent。收藏鍵與版本只在記錄的來源範圍內有意義。

- **兩種順序**。先存 PubMed 時，只新增 Zotero 定位，不重寫稿件筆記。先存 Zotero 時，後續成功驗證同一 PMID 才能升級，保留收藏定位、原引文鍵及作者筆記。重送相同資料不重複寫入。
- **停止條件**。識別碼、標題、年份、結構化作者順序、撤稿或更正標記、收藏版本等有衝突時，保留既有檔案並交研究者核對。主筆記有人工編修時阻止需要重寫它的升級。缺少警示不代表已查清撤稿狀態。只有一筆 DOI 的本機檔案需在 full 工具面明確呼叫 `resolve_reference_identity(reference_id, pmid)` 後才移轉，保留原始檔與筆記。
- **可重播範圍**。先跑 `pytest -q tests/test_reference_interop.py`。安裝本機 pubmed extra 後，執行 `pytest -q -m integration tests/test_reference_provider_smoke.py`。選配測試按鎖檔隔離安裝 Zotero Keeper，合成館藏套用真實 mapper 與 get_item，PubMed 的本機 HTTP 路由讀取同一份暖快取，再經 compact stdio 比對兩個空白工作區。雜湊包含快取時間，僅同一回應可比對。測試不查詢 NCBI、不連接真實 Zotero 館藏，也未驗證 Zotero 自行向 PubMed 抓取的路徑。

### 相容性測試

- **全文換版**。同一篇文章保留文獻識別。更換 PDF 後重算來源版本，檢查舊頁碼、段落、圖表與全文分析收據，列出需重審的主張。
- **報告與論文**。選定可分享的彙總結果，目的端重新核對原生專案、指定結果及收據摘要。只交換對應的定位與必要欄位。來源路徑、逐人資料、平台帳號及授權憑證不隨快照移動。重送相同來源與版本不重複寫入，同版異內容拒收，換版重開受影響的主張、圖與審查。
- **統合分析**。沿用 RDE 與 Workbench 的 evidence-synthesis-v2 工作成果。文獻、研究、組別與估計值分開識別。同一研究兩份報告不能算兩個獨立樣本。按結果、時間窗、分析母群、組別方向、分母、效應尺度、區間與共用對照核對。缺必要欄位時保留敘述與缺口，不自動合併。
- **宿主替代**。以宿主可用、不可用、拒絕分享、產物不合格四種情境重播。同一份示意圖要能開啟、有來源與揭露並通過同一審圖。流程圖另驗可編輯模型和計數，統計圖另驗數據與重算。人工核對與 Agent 預審各留紀錄。

### 規格何時升版

每次改動提交來源、相依消費者、修訂理由、可接受與應拒收的例子、遷移和回退方式。先保留 v1 樣例與語義。修正不改語義的文件或實作可沿用版本。v1 拒絕多餘欄位，新增選填欄位也會讓舊讀端拒收。新增必要語義、調整單位或識別範圍時以新版並存，先交付可讀舊版的讀端，再切換寫端。無損轉換才允許回寫舊版。無法復原原意時保留原檔並顯示缺口。若只有產品內部需要欄位，留在原生模型。

[共用測例](https://github.com/u9401066/med-paper-assistant/blob/master/schemas/research/conformance-v1.json)使用 workflow 選擇同目錄的 example.json，每例讀取一份全新範例。record 有值時依原始 ID 找到唯一記錄，否則選取根物件。以 set 做第一層欄位覆寫，null 是明示值。accept 須通過結構及關聯檢查，reject_schema 在結構層拒收，reject_semantics 通過結構仍須由語義驗證器拒收。任何通過都不證明收據真偽。

## 冒煙測試如何排程

從會阻斷交付的最小路徑開始，測完再依風險翻新。下表是本次實跑範圍，沒有共用一個全域發版開關。

| 範圍 | 實跑與限制 |
| --- | --- |
| mdpaper 核心 | verify_mcp_server_boot.py 載入 compact 12 與 full 118 個工具。platform-smoke 9 項通過，compact 代表呼叫 11 項成功，跳過須外部取回的 save_reference_mcp。Dashboard 建置及 VS Code smoke 84 項通過 |
| 受管 MCP | `pytest -o addopts='' -q tests/integration/test_zotero_sdk2_install_smoke.py` 逐個安裝五個鎖版 archive，SDK、工具面及代表操作全通過。無法據此認定真實文獻庫寫入、遠端查詢或畫布已驗收 |
| 交換契約 | `pytest -q tests/test_research_exchange.py`。21 例含 3 個接受、6 個結構拒收、12 個語義拒收。另用 JavaScript Ajv 核對結構結果，未在 Workbench 實作轉稿 |
| RDE | codex_rde_smoke.py 的 Quick Explore 產生未稽核報告。smoke_clinical_mcp.py 以 test_regression_models 的合成 Gaussian 資料與 study 規格（執行 `python -m pytest -q tests/test_codex_support.py` 可重播），480 筆、18 次 stdio 呼叫、嚴格報告、重啟重用與 39 個檔案核對通過。另測 journal-neutral-english-v1，含重繪共 70 個檔案通過。plos-column-v1 因缺授權 Arial 拒絕產圖。通用 full-yolo 對缺分析深度的輸入仍拒絕組裝終版 |
| Workbench | 建置、目錄比對、rde-contract／report-selection／evidence 共 25 項通過。另以 `RUN_RDE_INTEGRATION=1 npm test -- tests/rde-idle-integration.test.ts` 實測閒置復原。未驗整套瀏覽器部署或容器執行器 |
| 繪圖 | Draw With You 建置與 15 項測試通過。Academic Figures 的 bootstrap 與 presentation 66 項選測通過。未實測外部付費生圖或跨宿主協作 |

先修錯認結果、遺失來源和舊版批准等會誤導研究者的問題。再按任務驗選配缺席、失敗復原與宿主替代。每次只升一條依賴並重跑其消費端，退場前凍結可重播的舊檔案例。

### Phase A3c · 全文換版

- `tests/test_fulltext_replacement.py` 透過 compact MCP stdio 重播同一 PMID 的匯入、分析、換版及重審。使用 `reference_action` 的 `analysis_get`、`import_local`、`analysis_save` 和 `evidence_pack`。完整介面沿用 `import_local_papers`。輸入欄位與順序見[文獻技能](../../.claude/skills/reference-management/SKILL.md)。
- 新版先在空目錄驗證，舊版移到該文獻的 `.revisions/`。舊分析不再供撰稿使用。系統列出能由 citation key 或別名找到的 Markdown 引用行號。作者仍須核對間接引用、外部文件與尚未插入引文的主張。發布的匯出檔與手動筆記不會自動改寫。
- `tests/test_asset_aware_provider_smoke.py` 使用鎖版 v1.4.1 的 PyMuPDFExtractor、ManifestGenerator 和 SegmentationService。以兩份本機合成 PDF 及測試用 block、儲存介面重播頁碼變動，拒收混版 PDF 來源、Markdown 和 locator 雜湊。未實測遠端服務或 OCR。舊格式未附的雜湊無法回溯認證。
- 重播提供者案例時，在鎖定的 Asset-Aware 子模組以 `uv sync --frozen --no-dev` 建立獨立環境。在 mdpaper 設定 `ASSET_AWARE_PYTHON` 指向該環境的 Python 絕對路徑，選測 `python -m pytest -q -m integration tests/test_asset_aware_provider_smoke.py`。

### Phase A3c · 宿主示意圖

`tests/test_asset_review_flow.py` 使用合成 PNG 驗收宿主聲明，並走既有審圖、內容完整性與插圖流程。缺席或拒絕時停止。替換檔案後，原審圖收據失效。測例另涵蓋解碼失敗、權限未確認、未揭露、統計圖與流程圖冒用示意圖路徑。欄位見[圖表技能](../../.claude/skills/auto-paper/references/phase-5-asset-generation.md)。

`host_generation` 由宿主主動申報。程式可核對欄位、檔案和圖說，無法自行判斷未申報圖片的來源、作者授權真偽或期刊最新規定。這次沒有呼叫真實生圖宿主或付費服務。跨宿主實測列在 A6，最終背書由作者負責。
