# Phase 5: ASSET GENERATION SUB-PIPELINES

> auto-paper 的 reference 檔（progressive disclosure）；入口與 hard gate 見 [../SKILL.md](../SKILL.md)。
> **Read this when**: generating tables / figures / diagrams, handling missing asset data, or applying asset-tool fallbacks.
> 相關：[phase-5-section-writing.md](phase-5-section-writing.md)、[cross-tool-orchestration.md](cross-tool-orchestration.md)

---

#### Asset Generation Sub-Pipeline（Phase 5 Step 2）

每個 section 寫作前，依 asset_plan 生成所需資產：

```
FOR asset IN asset_plan[section]:
  SWITCH asset.type:

    CASE "table_one":
      1. analysis_action(action="list_data") → 確認資料存在
      2. analysis_action(action="detect_variables", filename=file) → 自動分類
      3. analysis_action(action="table_one", filename=file, groups=..., variables=...) → 產出表格
      4. draft_action(action="insert_table", filename=..., table_content=..., caption=...) → 插入草稿
      → ❌ 無資料檔 → 提示用戶提供，SKIP asset

    CASE "statistical_test":
      1. analysis_action(action="summary", filename=file) → 了解資料分佈
      2. analysis_action(action="test", filename=file, test_type=...) → 執行檢定
      3. 結果整合到 section 文字中
      → ❌ 不確定檢定方法 → 詢問用戶

    CASE "plot":
      1. analysis_action(action="plot", filename=file, plot_type=...) → 產生圖片
      2. draft_action(action="insert_figure", filename=..., image_path=..., caption=...) → 插入草稿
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
      1. Agent 依 asset_plan 說明 → analysis_action(action="plot") 或手動描述
      2. draft_action(action="insert_figure") 或 FLAG 需外部工具
```

| Asset Type       | 必要 MCP Tool                                   | 外部 MCP           | Fallback        |
| ---------------- | ----------------------------------------------- | ------------------ | --------------- |
| table_one        | `analysis_action(action="table_one")`           | —                  | 手動提供表格    |
| statistical_test | `analysis_action(action="test")`                | —                  | 描述預期分析    |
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
     b. 或 analysis_action(action="plot") / project_action(action="save_diagram")（如需圖形）
     c. 附 caption + 標記來源為 "agent-initiated"
     d. draft_action(action="insert_table") 或 draft_action(action="insert_figure") → 插入草稿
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
