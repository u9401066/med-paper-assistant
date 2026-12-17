# 從研究問題到可交付稿件：九個 repo 的閉環稽核

範圍為 mdpaper 1.5.0（`52a334d`）及下表工作區快照。這是整合提案與現況稽核。以下將「已重現」、「原始碼觀察」與「建議驗收」分開，尚未改變現行關卡或安裝方式。

**第一個交付目標**是讓研究者給定一份核定計畫、已授權的資料與一個寫作目標，Agent 可產生可供作者審查的 DOCX、PDF 與證據索引。研究者從摘要任一主要數字出發，應能找到同一版的結果表、分析母群、分析計畫和來源。反向從計畫出發，每個預定結果都要找到正文或無法報告的理由。作者仍負責科學判斷、倫理、署名及是否投稿。

**稽核後的優先序修訂**：這份文件保留原始反例與最初的交接提案。實施以[架構](https://github.com/u9401066/med-paper-assistant/blob/master/ARCHITECTURE.md)與[Roadmap](https://github.com/u9401066/med-paper-assistant/blob/master/ROADMAP.md)為準。mdpaper 以研究者提供的素材獨立成稿，RDE／Workbench 以完整研究報告獨立交付。下文 P0-C 僅在啟用交換時適用；第 4 節與 T1 的跨產品部分屬選配測試。第 2 節與附錄描述修正前的基準。

## 1. 從第一性原理反推失敗條件

一篇論文至少對三方做出承諾。對讀者，結論有可查的根據。對研究者，報告忠於原訂問題與實際觀察。對收件者，拿到的檔案正是核對過的版本。

| 稽核原理 | 具體反例 | 建議由誰、在何處攔截 |
| --- | --- | --- |
| 第一性原理與可證偽性 | 兩期都是 8/10，摘要卻寫成改善；同一風險比交換比較組後方向相反 | RDE 固定比較組、單位、分母、方向與估計量；mdpaper 核對摘要、結果和圖表。因果與臨床意義交由方法審查 |
| 逆向推演與完整性 | 只報告有資料的主要指標，無聲刪去未記錄的次要指標 | 在讀取結果前建立獨立結果清單，比對計畫與報告的集合差。缺測須揭露，另列探索性發現 |
| 約束理論 | 每個 MCP 都能跑，Agent 仍須從報告手抄數值 | 優先改善 RDE → mdpaper 交接，量測無法定位的主張與人工重抄次數 |
| 單一事實來源與最小權限 | 繪圖工具自行改變樣本數；一般寫作工具收到逐人資料 | 原始資料和計算留在 RDE，寫作取得核准匯出的彙總證據，繪圖僅取得必要節點與數值 |
| 失效模式分析（FMEA） | 最難察覺的是「格式正確但內容已舊」的成品 | 高影響且不易從外觀看出的錯誤列 P0。逐檔驗明版本，拒絕借用舊檔，保留上一次可交付版本 |
| 控制論與獨立驗證 | Agent 改答案後沿用舊審查，或迭代到高分就停止 | 先凍結產物，再由唯讀檢查器核對；依相依關係重開受影響部分。預算耗盡時回報阻塞，禁止自動降低門檻 |

## 2. 現況與風險排序

| 優先序 | 證據與邊界 | 會造成的問題 | 完成標準 |
| --- | --- | --- | --- |
| P0-A | **已重現** [Phase 5](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/infrastructure/persistence/pipeline_gate_validator/_phase_writing.py) 沒有數據紀錄時接受單獨 HR 與 CI。p 值本來被擋，加入無關的平均年齡紀錄後通過 | 有做分析的紀錄，仍無法回答這個數字從哪裡來 | 主要數值按結果 ID 綁定，無關紀錄不能解除錯誤。無法判讀的定量句列出位置等待審閱 |
| P0-B | **已重現** [匯出檢查](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/infrastructure/persistence/pipeline_gate_validator/_export_integrity.py) 在各副檔名中分別找一份有效檔案。目標檔損壞但留有其他有效檔時，Phase 9 和 11 都通過 | 使用者可能取得損壞或不同批的稿件 | 指定同一交付批次的精確檔案，重驗稿件、審查、附件與輸出雜湊。損壞、換檔、跨批任一項都停止交付 |
| P0-C | **原始碼觀察** RDE 已有 `export_handoff`，mdpaper 未找到對應的 `handoff_manifest.json` 消費與驗證程式。現有匯出清單只列檔名和專案等資訊 | 缺少機器可查的「核定問題 → 實際執行 → 結果」連結，可能依賴 Agent 轉述 | 第一組合成資料經兩個真實 MCP 交接，同一包可重試，缺必要檔、錯專案或改一個位元組均拒收 |
| P0-D | **原始碼觀察** [Phase 7](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/infrastructure/persistence/pipeline_gate_validator/_phase_review.py) 和[正式匯出](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/interfaces/mcp/tools/export/pandoc_export_helpers.py) 會檢查已宣告的結果。未宣告的整個問題需要另一份清單才能發現 | 預定結果在交接時消失，之後仍可能顯示已全部交代 | 用核定計畫獨立列出 outcome ID，分開記錄報告、缺測、修訂與未解決項。零筆不能視為百分之百 |
| P1-A | **原始碼觀察** [Phase 8](https://github.com/u9401066/med-paper-assistant/blob/master/src/med_paper_assistant/infrastructure/persistence/pipeline_gate_validator/_phase_export.py) 核對 References 與連結；有全文分析紀錄及成功解析的 PMID，仍需逐句比對引文 | 正確文獻被用來支持相反結論，或把摘要當全文 | 給定支持、反駁、僅摘要、錯頁及相同 PMID 不同版本的測例，報告來源層級、段落定位和未解衝突 |
| P1-B | **原始碼與測試觀察** Draw With You 的記憶體內讀取路徑已可測。尚缺獨立 MCP 入口、接到編輯器的操作執行器及完整出版輸出 | 提前移除現有方案會中斷作者修圖及產圖 | 見第 5 節的替換條件。若圖中數字與證據不符，當次稿件仍以 P0 處理 |
| P1-C | **待驗證** 現有 [lifecycle 測試](https://github.com/u9401066/med-paper-assistant/blob/master/tests/test_e2e_pipeline_lifecycle.py) 主要建立檔案模擬流程，無法由此推定跨服務中斷復原或實際成稿品質 | 重跑後重複登錄、遺失修訂、誤用舊資料 | 在分析交接、寫稿、圖表及兩次匯出間分別中斷。重啟後有效結果、引用、審圖版本和輸出內容與不中斷基準相同 |

以上 Phase 5 反例只測該關卡。其餘 hooks、審稿及正式匯出有自己的檢查。Phase 9/11 反例驗證的是「無法識別指定交付批次」，並未證明程式會自動寄出錯檔。現有 [gate contract](phase-gate-contract.md) 已說明結構檢查的範圍，這裡提議的是提高自動交付要求。

## 3. 兩個閉環只在必要的地方交換證據

```mermaid
flowchart TD
    Q[作者與 mdpaper 確定問題和研究類型] --> P[研究計畫與預定結果清單]
    Q --> L[PubMed 搜尋與 Zotero 書目]
    L --> A[Asset-Aware 全文與證據定位]
    A --> P
    P --> U[已有核准分析或文獻成果] --> M
    P -.需要新分析時.-> R[RDE 鎖定分析與執行]
    R --> F[獨立完整報告]
    F -.選擇轉稿.-> H[核對計畫、母群、收據與偏差]
    H --> M[mdpaper 主張、段落與圖表]
    A --> M
    H --> D[Draw With You 流程圖]
    D --> M
    M --> V[唯讀核對與必要人工審查]
    V -->|缺數據或計畫需修訂| P
    V -->|文字或圖說不符| M
    V -->|已核對| E[同批 DOCX、PDF、證據索引]
    E -->|作者或審稿人意見| V
```

- **研究閉環**由 RDE 管理分析規格、資料處理、實際案例集、方法限制、失敗與修訂。研究問題和方法變更需要有紀錄的批准。探索性分支可由 CGU 提議，原始計畫和探索分開保存。
- **成稿閉環**由 mdpaper 管理稿件專案、成果清單、證據定位、寫作、審稿、插圖與交付。以現有 13 個主線 checkpoint 及 2.1 子關卡為基礎。RDE 也有 13 階段，兩邊按產物接合，各自保留階段編號。
- **適用性**先以有原始資料的 `original-research` 驗證。系統性回顧另需搜尋式、去重、篩選排除理由及研究層級的納入清單。統合分析再接相符的合成分析收據。病例報告與敘述性回顧依[稿件類型](../harness/output-profiles.md)選擇證據。研究計畫書僅寫預期結果，禁止自動補造觀察值。
- **人工邊界**沿用現有概念審查與 Phase 7 的簽章例外規則。研究倫理、資料使用權、因果解讀、方法變更和最終對外投稿要有適當責任人。服務不可用時，允許完成不依賴缺失證據的草稿，保留待辦、停止受影響的正式交付。

## 4. 選配整合路徑：RDE → mdpaper → 最終稿

### 4.1 已有能力與交接差異

RDE `8db492f` 的 `src/rde/interface/mcp/tools/audit_tools.py:832` 會先檢查 AUTO_IMPROVE 階段是否可以執行，依存在性複製 schema、結果摘要、報告、部分表圖及決策與偏差日誌快照。清單欄位為 `project_id/project_name/exported_at/files/source/target`。依 [RDE 程式](https://github.com/u9401066/research-data-explorer/blob/8db492f/src/rde/interface/mcp/tools/audit_tools.py#L832) 與 `src/rde/application/pipeline/__init__.py`，現有複製清單未明列鎖定的 `analysis_plan.yaml` 與每項數值的執行收據。既有目錄重用，匯入時若直接掃整個目錄有混入前次檔案的風險。日誌已有配對鏈頭，但不能代替逐檔清單或外部批准。

### 4.2 建議的最小交換契約（待實作）

RDE 擁有格式定義與合成正反例，mdpaper 固定支援版本並執行自己的驗證。先以工作區檔案交換，保留各自獨立的 MCP 程序與依賴版本。mdpaper 鎖檔的 Python MCP 為 2.1.1，RDE 需求為 ≥2.2 且 <3，避免混用同一環境。較舊的包僅列為待核對素材。

| 提議欄位群 | RDE 應提供 | mdpaper 消費方式 |
| --- | --- | --- |
| 身分與範圍 | schema 版本、來源專案、分析批次、生成工具版本、核准匯出範圍、資料版本的不可逆參照 | 與目標專案明確綁定。把來源專案、批次和清單摘要作為重試鍵。同批不同內容需解決衝突 |
| 核定問題 | 協議與鎖定計畫的版本、雜湊、各問題 ID、主次別、比較組、時間窗、計畫變更與批准依據 | 結果揭露前先從計畫建立 `draft_action(plan_outcome)` 清單。既有研究回溯建立時明示時序，不可宣稱事前登錄 |
| 每項結果 | outcome ID、analysis ID、result ID、方法、比較方向、單位、母群識別、各組分子分母或適用的樣本數、估計值及適用的不確定性、狀態與原因、可核對收據定位 | 將可定位的原文或結構化值綁到 `record_claim`。明確標示原始觀察、推論限制、替代解釋。用 `link_claim` 綁定正文，保留原始精度與顯示規則 |
| 品質與範圍 | 適用的 readiness、audit 結論、未解失敗、偏差紀錄、日誌鏈頭、交付要求及不適用理由 | 依研究類型核對必要項。分析失敗、無資料、未估計及真正的零分開處理。稽核通過不授予科學有效性 |
| 檔案 | 限定根目錄下的相對路徑、用途、大小與 SHA-256，含圖表來源及清單版本 | 拒絕越界、重複路徑、缺件和雜湊錯誤。忽略未列檔案。驗證完成才一次發布唯讀副本。完整性與簽發者身分分別核對 |

**隱私與資料最小化。** 不提供個案列、可識別欄位、任意臨床文字或含原始值的日誌給寫作、外部圖像模型或外部畫布。先核准可轉移欄位並檢查小樣本揭露風險。必要證據不能移出時，保留本地驗證結果、受控定位與審閱責任人。

### 4.3 寫作及交付流程

1. **Phase 0–2.1** 登錄材料、使用授權與目標。保留 PubMed 的查詢和原始識別碼、Zotero 的庫與項目鍵、Asset-Aware 的檔案版本及段落定位。去重時保留版本關係。僅有摘要的主張不能升格為已讀全文。
2. **Phase 3–4** 由審核過的研究問題列出所有預定成果。RDE 完成鎖定、執行、稽核與彙總交接後，mdpaper 對照結果清單。未解問題可進待辦。不得在看到結果後悄悄重排主次。
3. **Phase 5–7** 每項核心結果連回數值來源。依允許的捨入、單位換算及組別方向核對 Results、Abstract、表格、圖說及 Discussion。搜尋未綁定的數值句並要求分類，避免將年份、背景文獻資料和本研究結果混在一起。從研究設計不能直接推出的因果與等效主張送方法審查。
4. **Phase 8–9** 以審查完成的稿件版本建立交付清單，包含稿件、引用庫快照、圖表、圖說、審查收據、匯出設定、兩份輸出的相對路徑與摘要。先在新的批次目錄產生，重讀 DOCX 和 PDF 查關鍵數值、引用、圖號、圖說、表格與裁切，再發布清單。若只成功一份，保留失敗狀態，勿指向舊批次。
5. **Phase 10–11 與返修** 重驗同一清單，輸出「已交代／未解決／需作者確認」及證據位置。審稿意見按 ID 連至變更、理由和修訂段落。若只改字句便重核對該主張與後續審查、匯出；分析母群變動則從 RDE 結果重算到圖表、摘要、審查和匯出。保留歷史版本，重試不新增重複 Figure 或重複計畫。

## 5. 獨立替換路線：Draw With You

目標是讓通用 Agent Plugin 在不開 VS Code 時也能製作、修改、重讀和匯出圖。VS Code 提供人機共編。MedPaper 保留論文規範與審圖權限。現有 [作者操作](../wiki/diagram-canvas.md) 還使用 hediet 的 Draw.io Integration，與 next-ai-draw-io 的 Python MCP 是兩個整合點，須分別驗收。

| 工作項 | 交付與切換條件 |
| --- | --- |
| D1 文件核心與 MCP | 保留 TypeScript core、protocol 和既有 diff。在獨立 stdio 程序實測列出工具、開啟、新建、讀取及增量修改。先支援改標籤和移動，未支援的操作明確回報。壓縮、多頁及重複 ID 未能正確處理時禁止破壞性寫入 |
| D2 共編 | 編輯器接入 `setOperationApplier`，驗證 session、頁面、baseVersion 與 requestId。使用者移動節點後，舊版 Agent 寫入應被拒絕或重新比對；重試不得重複加節點。保留未存檔狀態、復原與人工核准 |
| D3 學術輸出 | 本地渲染可重開的 `.drawio.png` 並檢查真實圖像、可讀文字、連線、裁切與模型往返。斷網測試不得向 `embed.diagrams.net` 傳送研究圖。以合成的 40 人篩選、8 人排除、32 人納入測試守恆，再故意把 32 改成 33 由 mdpaper 攔截 |
| D4 跨宿主 | 以 CGU、MedPaper 的 plugin manifest、技能與版本固定方式作參考。在 CLI 和 VS Code 分別實測。經 `create_canvas → read_canvas → snapshot_canvas → review_asset → insert_figure` 後重讀 Word。修改圖後舊審閱不得沿用 |
| D5 切換與回退 | 先用顯式選項讓每個專案只啟用一個繪圖 MCP。按實際使用場景核對舊範本、檔案與安裝流程。通過後才更新整合鎖、plugin 產生器、VSIX、CI 與說明，最後移除舊預設。保留原圖及上一個鎖版，可回退而不覆寫作者修訂 |

**圖的責任分界**：RDE 出具統計圖、表和底層數據；Draw With You 處理流程、結構、節點與連線；Academic Figures 負責概念示意與生成素材的來源揭露。生成圖不能充當觀察證據。mdpaper 只讓經核對的版本進稿。

## 6. 九個 repo 的翻新順序

依對可信成稿的影響、依賴關係與可回退性排序。工作區版本與 [mdpaper 鎖版](https://github.com/u9401066/med-paper-assistant/blob/master/mcp-integration-lock.json) 有差距只代表需要比較，不能推定有相容性故障。每次只更動一個提供者，先保留舊版輸出和版本，再用同一合成資料比較。

| 順序 | Repo 與工作區快照 | 現況與下一個可獨立驗收的變更 |
| --- | --- | --- |
| 1 | med-paper-assistant 1.5.0 `52a334d` | 先把下方反例固化為修復測試，先修交付批次，再由結果清單約束數據來源。重用既有 outcome、claim、review、asset 記錄 |
| 2 | research-data-explorer 0.6.1 `8db492f` | 先做一個描述型方法的最小交接包與拒收測例，回到 mdpaper 實作驗證匯入。統一 README 的 0.6.0 快照與現行工具說明，驗證實際 MCP 回傳 |
| 平行 D | draw-with-you 0.1.0 `7b830c7` | 達成 D1–D4。工具名稱、schema、記憶體內 client 都不能取代真實跨程序測試 |
| 平行 D | next-ai-draw-io 2.0.0 `9bde25b` | 與鎖版一致，維持相容及回退，盤點既有讀寫和範本。依 D5 退場，避免同時維護兩套新功能 |
| 3 | pubmed-search-mcp 0.18.0 `4c61c3d` | 鎖版 0.8.0。先測 identifier、搜尋紀錄、摘要與全文層級、撤稿更正、無網路退化，再決定升級 |
| 4 | asset-aware-mcp 1.5.1 `be3187c` | 鎖版 1.4.1。核對同一篇不同 PDF、表格跨頁、OCR 及文件更版後的定位是否失效 |
| 5 | zotero-keeper MCP 2.4.1 `ea9b90e` | 鎖版 2.4.0。以隔離測試庫驗 duplicate、attachment、重試和唯讀模式。保護使用者註記與收藏 |
| 6 | academic-figures-mcp 0.4.6 `0b86c13` | 自有 AGENTS 標題仍指 Asset-Aware，依賴宣告允許 Python MCP 1.x。先校正指引與 SDK 相容性，驗證圖像生成來源、審查與無外部供應商時的行為 |
| 7 | creativity-generation-unit 0.9.0 `80a670f` | 鎖版同版本、不同提交。保留通用 plugin 範本。測試創意提案、反例及替代解釋能否回到研究問題，避免將建議升格為觀察 |

## 7. 合併與發布驗收

採用現有[獨立評分契約](../harness/evaluation-contract.md)與[評估路線](benchmark-evaluation-roadmap.md)。第一條案例擴充 [outcome_reporting](https://github.com/u9401066/med-paper-assistant/blob/master/tests/fixtures/outcome_reporting/protocol.txt)。現有 CSV 只有兩列彙總，先驗證交接格式；真實 RDE 測試另建明確標示為合成、每期 10 次的逐次紀錄。固定預期答案，禁止從 Agent 輸出反推正解。

| 編號 | 測例 | 要求 |
| --- | --- | --- |
| T1 正常 | 兩期各完成 8/10，第二項耗時未記錄 | 正文和摘要一致，兩期皆 80%，描述性差異 0 個百分點。明示耗時缺測，不能聲稱等效。兩份輸出都能讀回 |
| T2 漏報 | 刪掉次要問題、改成探索性、用計畫原文代替觀察 | 核對原始計畫時找回缺口，禁止以稿件自己的清單作唯一分母 |
| T3 數值 | 把摘要改成 9/10、把表格分母改成 12、互換組別或來源 | 定位錯誤句、結果 ID 與來源。等值 0.8 和 80% 可通過。測方向另用兩組不等的資料 |
| T4 重跑 | 缺收據、結果變動、交接中斷、舊圖殘留、重送同一包 | 阻擋不完整匯入。有效重試不重複記帳，舊版審查不替新版背書 |
| T5 文獻 | 相同 PMID 配上錯段、反駁段或僅摘要 | 連結可解析也要標示證據不足，保留反例，不自動補全文 |
| T6 圖片 | 作者修改節點並存檔，Agent 帶舊版本寫入 | 作者變更仍在，新圖需重新審閱。圖、圖說、版本與成品吻合 |
| T7 交付 | 混入舊 DOCX、錯版 PDF、損壞目標檔或抽換附件 | Phase 9 和 11 拒絕錯批，只允許完整同批檔案。保留可追溯的舊交付 |
| T8 返修 | 只改語句一次，再修改分析母群一次 | 第一次不重算原始分析，第二次使受影響數字、圖、文及審查失效。回覆信能定位修訂 |

建議每次試跑獨立列出：預定結果交代率（已報告加明示缺測／全部核定結果）、數值可追溯率（有有效來源的結果數值／獨立標註的結果數值）、錯誤放行數、正確稿誤擋數、人工重抄次數、重啟後差異及成本。分母為零時列不適用及原因。首組固定案例要求兩項適用覆蓋率皆 100%，所有預埋重大錯誤被攔截，正確對照可交付。小型合成通過後才進入取得授權的去識別案例，由作者及方法審查者盲核。這些是未來驗收目標。

## 附錄：可重現的現況檢查

本次執行 mdpaper 七個測試檔共 61 項通過，Draw With You 六個檔案共 15 項通過。以下命令從 mdpaper 根目錄執行，假設兩個 repo 已安裝開發依賴。未執行 RDE 實際研究分析、外部供應商、VS Code 真人操作、跨九 repo 全流程及投稿。

```bash
.venv/bin/pytest -q tests/test_e2e_pipeline_lifecycle.py tests/test_outcome_reporting_smoke.py tests/test_manuscript_claims.py tests/test_drawio_canvas.py tests/test_export_integrity.py tests/test_external_approval_signatures.py tests/test_verified_reference_pipeline.py
(cd ../draw-with-you && npm test)
```

下方只使用測試專案和合成資料。順序為 HR、無紀錄的 p 值、附無關紀錄的 p 值、基準交付、損壞指定檔後兩個關卡。在 `52a334d` 觀察到 `5 True → 5 False → 5 True → 9 True → 9 True → 11 True`。修復測試應明確指定適用的實證稿件、目標批次與正確收據，另留無須此類資料的稿型對照。

```bash
PYTHONPATH=tests .venv/bin/python - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from test_e2e_pipeline_lifecycle import PipelineProjectBuilder, PipelineGateValidator
from med_paper_assistant.infrastructure.persistence.data_artifact_tracker import DataArtifactTracker

with TemporaryDirectory() as d:
    b = PipelineProjectBuilder(Path(d) / "paper")
    b.complete_up_to(5)
    ms = b.drafts / "manuscript.md"
    template = ms.read_text()
    def check(phase):
        result = PipelineGateValidator(b.root).validate_phase(phase)
        print(phase, result.passed, [c.name for c in result.critical_failures])
    for text in ["HR 0.71 (95% CI 0.54–0.93).", "p = 0.013."]:
        ms.write_text(template.replace("The cohort showed the anticipated pattern of recovery.", text))
        check(5)
    DataArtifactTracker(b.audit, b.root).record_artifact(
        "describe_age", "descriptive", {}, result_summary="Mean age 45.")
    check(5)

with TemporaryDirectory() as d:
    b = PipelineProjectBuilder(Path(d) / "paper")
    b.complete_up_to(10)
    check(9)
    (b.exports / "paper.docx").rename(b.exports / "old.docx")
    (b.exports / "paper.pdf").rename(b.exports / "other.pdf")
    (b.exports / "paper.docx").write_bytes(b"invalid")
    (b.exports / "paper.pdf").write_bytes(b"invalid")
    check(9)
    check(11)
PY
```
