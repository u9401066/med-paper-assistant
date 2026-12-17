# 研究者主導的生醫研究工具群

本頁是 mdpaper 的整合與貢獻規範。其他 repo 可以按版本採用。現有介面、合成範例及未完成的整合分開標記。參閱[架構](https://github.com/u9401066/med-paper-assistant/blob/master/ARCHITECTURE.md)、[里程碑](https://github.com/u9401066/med-paper-assistant/blob/master/ROADMAP.md)、[初次稽核](academic-loop-audit.md)及[程式關卡](phase-gate-contract.md)。

## 一、哪一方對結果負責？

用「拿掉一個元件，哪一項交付仍成立」決定依賴方向。臨床研究人員可以交付完整分析報告而不寫稿，也可以只帶承認的外部分析和原始文獻完成論文。投稿、署名、倫理、資料使用範圍、方案變更與科學解讀保留給有權限的人。不得自動把探索升格為預先指定分析。

[手機版流程圖 PNG](../assets/research-paths-zh-TW.png) · [各 repo 的依賴與資料模型](dependencies-and-models.md)

下圖實線為產品內的責任，虛線為需明確選擇的交換。各自使用原有的儲存、版本與授權。

```mermaid
flowchart LR
    subgraph Writing[論文主線]
      L[PubMed、Zotero、Asset-Aware] --> M[mdpaper]
      U[已有研究成果與研究計畫] --> M
      G[CGU 與圖形工具] --> M
      M --> V[審稿紀錄與作者待決項] --> P[供作者審閱的稿件]
    end
    subgraph Research[資料探索與完整報告主線]
      W[Workbench 工作區與執行器] <--> R[RDE MCP]
      R --> F[研究報告、限制、偏差及數值收據]
    end
    F -.核准的彙總證據.-> X[交換契約 v1]
    X -.目的端重驗.-> M
```

| Repo | 責任與輸入 | 可交換的輸出及消費端檢查 |
| --- | --- | --- |
| med-paper-assistant | 論文專案、既有分析和文獻，管理預定結果、主張、段落、論證與返修 | 稿件、圖表、逐項回應、審查差異及作者待決清單。Phase 7 完成只表示預審條件滿足 |
| research-data-explorer | 獨立 MCP。接資料與核定分析計畫，管理方法、母群、執行、失敗、偏差、統計表圖和完整報告 | 自有報告驗收。可選提供彙總結果與收據，接收方核對方案、案例集、單位、方向與實際執行範圍 |
| research-workbench | RDE 的平台。管理收件、工作區與使用者隔離、資料版本、計畫審閱、研究帳本、執行器與報告呈現 | 保留平台專案及授權。與 RDE 核對 source ID、收據、重試及渲染。不得以可讀取工作區推定同意跨平台傳送 |
| pubmed-search-mcp | 搜尋策略、來源、查詢時間與文獻 ID | 查詢紀錄與 metadata。區分原始提供者、Agent 筆記及作者筆記；已找到 PMID 仍須核對實際引文 |
| zotero-keeper | 收藏庫、項目和附件 | 庫及項目鍵、版本、附件定位。去重保留原有關聯，寫回與刪除依原權限 |
| asset-aware-mcp | PDF、DOCX、表格與圖形解析 | 來源版本、頁碼、段落、表格或儲存格定位。換版後重新定位，摘要不能替代全文 |
| creativity-generation-unit | 問題、研究假設、競爭解釋及反例 | 候選與淘汰依據。作者裁決後方可修訂問題，構想不能當觀察 |
| academic-figures-mcp | 學術示意圖、生成與修訂 | 圖像、產生方式、模型、來源及揭露。人工核對概念正確性，不作統計證據 |
| draw-with-you | 通用協作繪圖，目標支援檔案模式與主持編輯器 | 目標為可編輯模型、版本差異與本地渲染快照。驗收過期操作拒絕、人工調整保留與 PRISMA 計數後才切換 |
| next-ai-draw-io | 既有受管 MCP，保留模板和歷史圖相容性 | 退場前固定舊版，避免雙重註冊。VS Code 的 hediet 畫布另行驗收，提示 SVG 不可交稿 |

**版本依據。** 現有受管 MCP 以 [integration lock](https://github.com/u9401066/med-paper-assistant/blob/master/mcp-integration-lock.json) 為準。RDE 與 Workbench 不隨 mdpaper 啟動。本次檢視 Workbench 0.3.1（`be1475eb8e0f5f7ebaf8a66074bced3ff07180cb`）的 `server/evidence/engine.ts`、`server/evidence/publication.ts`、`shared/rde-analysis-catalog.json`，以及 RDE 0.6.1（`8db492f5b75b172915f19c7210d1e038210b0b87`）的 `docs/evidence-publication.md`、`src/rde/interface/mcp/tools/audit_tools.py` 和合成交接測例。Workbench 檢查 `evidence-synthesis-v2`，以 `import_evidence_source` 傳入 bundle 摘要，核對 project/source 後以收據摘要呼叫 `render_evidence_study`。這是平台與 RDE 的內部合約。舊合成 ZIP 的執行器和目前 Workbench 的 R 程式雜湊不同，歷史重播需沿用封存版本。

**本次靜態核對**：兩邊的 `analysis_catalog.json` 與 `rde-analysis-catalog.json` 位元組相同（SHA-256 `bf0841aece675e6702c11fd627f471d5a0db898835447cc695da67bd55d556bc`）。RDE 封存的 `workbench-handoff.zip`（SHA-256 `3cedb20b499dfe23fc203ba55c22620327b67ab5be63be8bd8044ba1436492ae`）內 27 個列管檔案的大小與雜湊皆符合 bundle。另已執行 RDE 合成研究、Workbench 建置與實際 MCP 重啟復原。尚未重跑封存的 R 研究或部署平台。

## 二、六類共同交換契約

[參考模型](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/domain/value_objects/research_exchange.py)擁有 [JSON Schema](https://github.com/u9401066/med-paper-assistant/blob/master/schemas/research/exchange-v1.schema.json) 的生成權。生產者擁有來源真相與原生資料模型。v1 是選配、單一專案、來源端輸出的固定版本快照，不要求共用資料庫、部署或 Python 環境。其他 repo 尚未接線。RDE 的 `export_handoff` 檔名清單不能單獨授予數值可信度。

| kind | 來源與最低內容 | 失效或停止條件 |
| --- | --- | --- |
| project | 一個專案，workflow 為 manuscript 或 research_report，附 project_type | 不支援的 schema_version 或工作流拒收 |
| evidence | 文件摘要、精確定位、證據層級 | 來源變更須重讀。protocol 不能單獨佐證已發生的結果 |
| analysis | outcome、母群、方法、來源 ID、執行與收據識別、recorded 或 computed | 估計值必須附單位。失敗及缺測必須有原因且不得填零。比較方向、信賴區間及分析集須查原始收據 |
| artifact | 報告、稿件、圖、表或補充資料的雜湊與上游 ID | 上游或圖說修訂要產生新版本，重核對相依項 |
| review | 目標 ID 與雜湊、輪次、審讀方式、問題位置與處理狀態 | 目標已改則不能沿用舊結論。爭議保留原始意見 |
| decision | 人工決策的目的、目標版本、狀態與外部收據摘要 | pending 無收據。accepted 或 declined 需另驗簽發者、範圍、效期與權限。任何欄位均不能直接授予權限 |

每筆記錄都有快照內唯一 ID、producer 和正整數 revision。引用依序向前解析。版本、未知欄位和型別先用 Schema 檢查，ID 唯一、跨項相依、狀態及版本一致性再用參考驗證器檢查。下列兩份範例全為合成資料，摘要是測試佔位值，僅示範交換格式。從 mdpaper 根目錄使用專案環境執行：

```bash
.venv/bin/python scripts/research_exchange.py --check schemas/research/manuscript.example.json
.venv/bin/python scripts/research_exchange.py --check schemas/research/research_report.example.json
.venv/bin/python scripts/research_exchange.py --schema > schemas/research/exchange-v1.schema.json
```

**驗證邊界**：此 CLI 不讀取研究檔案內容、不執行分析、不驗簽，也不觸發匯入。下圖是後續轉稿所需的完整判定順序，目前僅有中間的結構與關聯驗證。

```mermaid
flowchart TD
    A[完整報告已交付] --> B{研究者另行授權轉稿？}
    B -->|否| C[完成並留在來源端]
    B -->|是| D[選取允許的彙總結果及定位]
    D --> E{結構、版本與引用一致？}
    E -->|否| F[拒收並回報問題]
    E -->|是| G{權限、實際檔案和方法收據可信？}
    G -->|未驗或衝突| F
    G -->|已核對| H[對應目的專案，建立來源快照]
    H --> I[重新審查論文主張]
```

消費端應採來源專案、版本和快照摘要去重。相同版本異內容停止，保留舊版及差異。不轉出逐人資料、未授權全文、機密審稿、敏感日誌或可回推個人的小群組。公開案例先檢查授權與揭露風險。v1 採嚴格欄位集，修改欄位或語義須評估舊消費端，無法兼容時另立版本，保留舊收據和可讀方式。

## 三、宿主與多 Agent 合作規則

| 情況 | 執行與恢復 |
| --- | --- |
| 僅檔案或對話 | 讀取可存取的產物和規範，列出缺少的 MCP 與未完成檢查，不虛報執行 |
| 單 Agent 加 MCP | 先確認工作區、工具及 schema。逐篇文獻、逐個審查面向讀寫，結束一項就保存。換宿主先核對專案和來源版本 |
| 可授權委派 | 宿主提供機制且任務允許時，主 Agent 按 PMID 或方法、統計、領域切分。每項指定任務 ID、允許材料、版本、預算、回傳格式與停止條件。互不相依者才並行 |
| 委派失敗、資料衝突 | 主 Agent 唯一寫入共享稿件與回應。按 ID 去重，過期重讀，缺項可循序重做，涉及研究判斷則列明衝突、影響和候選處理方式交研究者 |

主 Agent 應記錄實際執行者、模型（未知則標明）、證據定位和限制。多角色自審、多 Agent、跨模型、獨立重算、人工雙審分開記載。預審每輪都要有具體問題、作者回應、稿件修訂及複查；第一輪重建主要比較，第二輪檢查修訂後全文和替代解釋，必要時按既有規則繼續或停止。作者收到差異、未決項與版本資訊。審閱過程可匯出草稿，技術檢查通過不得代替人類背書。

## 四、各 repo 共用開發準則

參考 [NSForge 開發規則](https://github.com/u9401066/nsforge-mcp/blob/06562e359311a7289621801ca00989463f42621f/AGENTS.md)及[責任分工](https://github.com/u9401066/nsforge-mcp/blob/06562e359311a7289621801ca00989463f42621f/docs/responsibilities.md)。NSForge 是設計參照，無執行期依賴。以下為共同變更檢核表，各 repo 獨立鎖版與發布。開發提交遵循根目錄 AGENTS.md，僅執行暫存選測。共用段落（標記 `research-development:v1`）與 `.githooks/pre-commit` 以 mdpaper 為來源，修改時比對各 repo 副本。專屬守門留在各自的 `.githooks/check-project`。

新增工具或欄位前，先依[相依與資料模型規範](dependencies-and-models.md)定位責任端，檢查宿主能否在授權範圍內交付同等產物。更動 v1 需同時跑[結構及語義測例](https://github.com/u9401066/med-paper-assistant/blob/master/schemas/research/conformance-v1.json)。

1. **先寫前提與反例**。列出研究者要決定什麼、輸入、核准範圍、產物、責任端、失敗情境和退出方式。先查原有工具、規格與版本。新增引擎需交代無法重用的理由。
2. **讓可重算工作可重播**。Agent 規劃與說明，計算與結構判定交工具。區別本次執行、引用歷史結果及尚未核對。記錄來源、方法、版本、限制與實際輸出。缺測、矛盾、未決、失敗不可相互代替。
3. **核心獨立**。Domain 不做 I/O；應用層協調，Infrastructure 接檔案與後端，MCP、CLI、UI 共用結果語義。使用端保留研究規約、權限與資料。提供端只收可分享的最小失敗樣例。禁止引入其他 checkout 為必需的測試依賴。
4. **同步更新介面**。以規格或模型為唯一來源，連同呼叫端、工具清單、拒收測例、文件及發行副本一起更新。淘汰重複入口，保留可審查歷史。各服務獨立安裝，驗證鎖版與協定，禁止強制覆蓋不兼容依賴。
5. **先選測，後宣稱**。開發時只跑受影響的本機測例。測正常、拒收、選配缺席與恢復。先凍結再評分，避免產生者自評當真值。記錄實跑版本、通過、失敗、跳過及未驗範圍，區分單元測試、真 MCP、宿主與部署。
6. **為人類維護說明**。README 說明獨立成果、可選接入和限制，架構與流程分別圖解邊界和停止條件。從實際投稿及審稿經驗整理去識別的反例、修正與回歸測例，不公開機密原件。規格改動同步能力表、Roadmap 與工作記憶。
