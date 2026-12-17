# Phase 5: ASSET GENERATION SUB-PIPELINES

> auto-paper 的 reference 檔（progressive disclosure）；入口與 hard gate 見 [../SKILL.md](../SKILL.md)。
> **Read this when**: generating tables / figures / diagrams, handling missing asset data, or applying asset-tool fallbacks.
> 相關：[phase-5-section-writing.md](phase-5-section-writing.md)、[cross-tool-orchestration.md](cross-tool-orchestration.md)

---

#### Asset Generation Sub-Pipeline（Phase 5 Step 2）

先讀 asset_plan、期刊政策、資料授權及本次宿主實際提供的工具。逐項判斷能否交付所需格式、來源與驗證紀錄。宿主已可完成時直接使用，不重複啟動相同功能的 MCP。工具名稱或宿主有生圖按鈕只代表候選能力。

- **概念示意圖**可由獲准的宿主原生生圖。先核對期刊生成式圖像政策。禁止將可識別資料、未獲准的稿件或圖像交給外部服務。若宿主不支援才考慮已授權的專用工具或作者交圖。不得用生成圖代替實驗影像。
- **流程圖**保留可編輯來源及對應渲染圖，逐項驗證分支與人數。宿主缺少渲染器時保留待辦。**資料圖**必須出自可重算的數據與方法。森林圖與漏斗圖需可查回效應量、方向及納入研究，不接受生成式仿圖。
- **所有路徑**在專案 results/figures/ 保存有版本的實檔，在 .audit/ 記下來源、工具、模型與版本（未知明記）、授權範圍、依據、SHA-256 和所需揭露。開圖核對內容、標籤、裁切及浮水印。依下方 flow_diagram 步驟 3–4 用 analysis_action 審圖、插入及查驗匯出。圖或圖說有變動須重審。無法取得檔案、缺權限或未通過就記錄缺件，交作者裁決。

宿主原生生圖時，將 `host_generation` 物件交給 `analysis_action(action="review_asset", ...)`。未提供能力用 `status="unavailable"`，徵詢作者交圖或另行授權。拒絕分享用 `status="declined"`，停止，不得另送服務。這兩種狀態不產生通過收據，不能拿同名舊圖替代。

成功時提供 `status="generated"`、`purpose="schematic"`、`source`（宿主、模型、版本）、`sha256`（本機圖檔）及 `disclosure`（圖說內逐字揭露）。僅在確認分享範圍、期刊政策及未含敏感資料後，才能將 `sharing_authorized`、`journal_allows`、`no_sensitive_data` 各設為 true。若無法確認，停止並交給作者。聲明、圖檔和圖說一起接受審查，圖檔換版必須重新審查。

每個 section 寫作前，依 asset_plan 生成所需資產：

```
FOR asset IN asset_plan[section]:
  SWITCH asset.type:

    CASE "table_one":
      1. analysis_action(action="list_data") → 確認資料存在
      2. analysis_action(action="detect_variables", filename=file) → 自動分類
      3. analysis_action(action="table_one", filename=file, groups=..., variables=...) → 產出表格
      4. analysis_action(action="insert_table", draft_filename=..., table_content=..., caption=...) → 插入草稿
      → ❌ 無資料檔 → 提示用戶提供，SKIP asset

    CASE "statistical_test":
      1. analysis_action(action="summary", filename=file) → 了解資料分佈
      2. analysis_action(action="test", filename=file, test_type=...) → 執行檢定
      3. 結果整合到 section 文字中
      → ❌ 不確定檢定方法 → 詢問用戶

    CASE "plot":
      1. analysis_action(action="plot", filename=file, plot_type=...) → 產生圖片
      2. 核對原始結果，依 flow_diagram 步驟 3–4 審圖後插入並驗收
      → ❌ 圖表不合理 → 提供替代建議

    CASE "flow_diagram":  (CONSORT, PRISMA, study flow)
      1. 對照研究紀錄核對節點、分支與人數。作者要共同編修時，先以原生 draw.io XML 呼叫
         project_action(action="create_canvas", slug=..., filename="study-flow.drawio", content=...)。
         請作者開啟 MedPaper: Open Diagram Canvas，修改圖形後用 Draw.io: Convert To...
         存成 study-flow.drawio.png。收到作者交回後，以 read_canvas 讀回模型，呼叫
         project_action(action="snapshot_canvas", slug=..., filename="study-flow.drawio.png")。
         保存回傳的 PNG 檔名及 SHA-256。已有工作圖時，先讀取再建立修訂稿。
      2. 若作者指定 Mermaid，使用 project_action(action="render_flowchart", slug=...,
         filename="study-flow.mmd", content=...)。MCP 主機需有 mmdc 和瀏覽器。
         保留回傳的版本化 .mmd 與 PNG。舊 draw.io MCP 的提示 SVG 不能作為稿件圖表。
      3. 開啟實際圖片，核對標籤、箭頭、數字與裁切，再以回傳的 PNG 檔名呼叫
         analysis_action(action="review_asset", asset_type="figure", filename=..., observations=...,
                         rationale=..., proposed_caption=..., project=...)。
         遵循審圖回條，通過後用相同圖說呼叫 analysis_action(action="insert_figure",
         filename=..., caption=..., draft_filename=..., after_section=..., project=...)。
      4. 由 C7b 核對計畫、manifest 與章節中的圖片。完成論文審閱後匯出 Word，
         確認文件的圖片關聯指向 word/media/ 中的流程圖。若渲染失敗，記錄待處理資產。

    CASE "custom_figure":
      1. 依用途選擇宿主示意圖、流程圖或可重算的統計圖路徑
      2. 完成來源記錄與審圖後再插入。示意圖需作者核對科學內容
```

| Asset Type       | 必要 MCP Tool                                   | 外部 MCP           | Fallback        |
| ---------------- | ----------------------------------------------- | ------------------ | --------------- |
| table_one        | `analysis_action(action="table_one")`           | —                  | 手動提供表格    |
| statistical_test | `analysis_action(action="test")`                | —                  | 描述預期分析    |
| custom_figure    | 依用途選路徑，審圖、插圖 | 宿主可生示意圖時跳過 | 已授權工具或作者交圖 |
| plot             | `analysis_action(action="plot")`                | —                  | 描述圖表需求    |
| flow_diagram     | `create_canvas`、`snapshot_canvas` + 審圖、插圖 | `drawio` 🔸        | Mermaid CLI     |
| forest_plot      | ❌ 缺少                                         | `meta-analysis` 🔸 | R/Python script |
| funnel_plot      | ❌ 缺少                                         | `meta-analysis` 🔸 | R/Python script |
| PRISMA_diagram   | `create_canvas`、`snapshot_canvas` + 審圖、插圖 | `drawio` 🔸        | Mermaid CLI     |

#### Agent-Initiated Asset Generation（寫作中自主新增圖表）

Phase 4 的 asset_plan 無法預見所有需求。寫作過程中 Agent 可能發現需要 **文獻比較表**、**方法對照表** 等。

```
觸發條件（Phase 5 Step 3 寫作中）：
  - 引用 ≥3 篇文獻做比較 → 考慮 literature_summary_table
  - 描述多種方法/技術差異 → 考慮 comparison_table
  - 概念或架構複雜 → 考慮 concept_diagram

流程：
  1. 檢查 journal-profile.yaml → pipeline.assets.agent_initiated.enabled
  2. 檢查類型是否在 allowed_types 中
  3. 檢查目前圖/表數量是否已達 assets.figures_max / tables_max
  4. IF 可新增:
     a. 用 Markdown 表格撰寫（文獻比較表、方法對照表等）
     b. 或依上述用途與授權選擇圖形來源
     c. 附 caption + 標記來源為 "agent-initiated"
     d. 表格走 analysis_action(action="insert_table")。圖片依 flow_diagram 步驟 3–4 審圖後插入
     e. 更新 asset_plan（追加到 plan.metadata.changelog）
     f. 記錄到 .audit/: 為何新增、依據哪些文獻
  5. IF 已達上限:
     → 評估是否替換低優先級 asset
     → 或以文字描述替代，不生成實際圖表

常見 Agent-Initiated Assets：
  - 「Table X. Comparison of [topic] across studies」 → 文獻整理表
  - 「Table X. Characteristics of included studies」 → SR/Review 常見
  - 「Figure X. Conceptual framework of [approach]」 → 架構圖
```
